"""HTTP API for the Curbcut web app.

The CLI is built for running an evaluation over a fixed corpus. This is built for
the other audience: a developer with one broken page who wants it fixed and wants
to see the evidence before they merge anything.

Three things it exposes that the CLI cannot:

  * scanning is free and instant, so you can look before you spend anything
  * a run streams: every tool call, every verification, every gate verdict arrives
    as it happens rather than as a summary at the end
  * the before/after screenshots, the diff and the gate results land in one view

Start it with `python -m curbcut serve`.
"""

from __future__ import annotations

import asyncio
import json
import shutil
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from fastapi import Body, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse

from . import harness
from .agent import AgentConfig, remediate_case
from .memory import FixMemory

REPO_ROOT = Path(__file__).resolve().parents[2]
CASES_DIR = REPO_ROOT / "cases"
RESULTS_DIR = REPO_ROOT / "results"
WEB_DIR = REPO_ROOT / "web"
JOBS_DIR = REPO_ROOT / "results" / "_web_jobs"

MAX_HTML_BYTES = 800_000
ALLOWED_FILES = {
    "before.png",
    "after.png",
    "diff.png",
    "output.html",
    "input.html",
}


@dataclass
class Job:
    id: str
    title: str
    status: str = "queued"
    created: float = field(default_factory=time.time)
    events: list[dict] = field(default_factory=list)
    listeners: list[asyncio.Queue] = field(default_factory=list)
    result: dict | None = None
    error: str | None = None
    case_dir: Path | None = None
    run_dir: Path | None = None

    def emit(self, event: dict) -> None:
        self.events.append(event)
        for queue in list(self.listeners):
            try:
                queue.put_nowait(event)
            except asyncio.QueueFull:  # pragma: no cover - listener fell behind
                pass


JOBS: dict[str, Job] = {}

# Swagger lives at /api/swagger: /api/docs serves the project's own
# documentation, and FastAPI's default would silently shadow it.
app = FastAPI(title="Curbcut", docs_url="/api/swagger", openapi_url="/api/openapi.json")

# The Next.js dev server runs on its own origin and talks to this API directly
# rather than through a proxy, because a proxy hop buffers server-sent events and
# the live agent stream is the whole point of the run view.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


# --------------------------------------------------------------------------- #
# Corpus and scanning
# --------------------------------------------------------------------------- #

_corpus_cache: list[dict] | None = None


def _load_corpus() -> list[dict]:
    global _corpus_cache
    if _corpus_cache is not None:
        return _corpus_cache
    items = []
    for case_dir in sorted(CASES_DIR.iterdir()):
        meta_path = case_dir / "case.json"
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        # Prefer a violation count already measured during the evaluation over
        # re-scanning twelve pages every time someone loads the page.
        counts = None
        for config in ("b0", "b1", "final"):
            report = RESULTS_DIR / config / case_dir.name / "before.axe.json"
            if report.exists():
                data = json.loads(report.read_text(encoding="utf-8"))
                counts = {
                    "nodes": data.get("nodeCount", 0),
                    "rules": data.get("ruleCount", 0),
                    "impact": data.get("impactCounts", {}),
                }
                break
        items.append(
            {
                "id": meta["id"],
                "title": meta["title"],
                "persona": meta.get("persona", ""),
                "difficulty": meta.get("difficulty", "medium"),
                "why": meta.get("why_realistic", ""),
                "seeded": meta.get("seeded_issues", []),
                "counts": counts,
            }
        )
    _corpus_cache = items
    return items


@app.get("/api/corpus")
async def corpus() -> JSONResponse:
    return JSONResponse(_load_corpus())


def _resolve_source(payload: dict) -> tuple[str, str]:
    """Return (title, html) for either a corpus case or pasted markup."""
    case_id = (payload.get("caseId") or "").strip()
    html = payload.get("html") or ""

    if case_id:
        case_dir = CASES_DIR / case_id
        if not (case_dir / "input.html").exists():
            raise HTTPException(404, f"Unknown case '{case_id}'")
        meta = json.loads((case_dir / "case.json").read_text(encoding="utf-8"))
        return meta["title"], (case_dir / "input.html").read_text(encoding="utf-8")

    if not html.strip():
        raise HTTPException(400, "Provide either caseId or html")
    if len(html.encode("utf-8")) > MAX_HTML_BYTES:
        raise HTTPException(413, f"HTML exceeds {MAX_HTML_BYTES // 1000} KB")
    title = (payload.get("title") or "Pasted page").strip()[:120]
    return title, html


@app.post("/api/scan")
async def scan(payload: dict = Body(...)) -> JSONResponse:
    """Scan a page without changing anything. Free, and no model is involved."""
    title, html = _resolve_source(payload)
    workdir = JOBS_DIR / f"scan-{uuid.uuid4().hex[:8]}"
    workdir.mkdir(parents=True, exist_ok=True)
    page = workdir / "input.html"
    page.write_text(html, encoding="utf-8")
    try:
        report = await asyncio.to_thread(harness.scan, page)
    except harness.HarnessError as exc:
        raise HTTPException(500, str(exc)) from exc
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    return JSONResponse(
        {
            "title": title,
            "nodeCount": report.get("nodeCount", 0),
            "ruleCount": report.get("ruleCount", 0),
            "weightedSeverity": report.get("weightedSeverity", 0),
            "impactCounts": report.get("impactCounts", {}),
            "violations": report.get("violations", []),
            "incomplete": report.get("incomplete", []),
            "axeVersion": report.get("axeVersion"),
            "words": report.get("fingerprint", {}).get("wordCount", 0),
        }
    )


# --------------------------------------------------------------------------- #
# Remediation jobs
# --------------------------------------------------------------------------- #


async def _run_job(job: Job, title: str, html: str) -> None:
    job.status = "running"
    job.emit({"kind": "status", "status": "running", "t": time.time()})

    base = JOBS_DIR / job.id
    case_dir = base / "case"
    run_dir = base / "run"
    case_dir.mkdir(parents=True, exist_ok=True)
    job.case_dir, job.run_dir = case_dir, run_dir

    (case_dir / "input.html").write_text(html, encoding="utf-8")
    (case_dir / "case.json").write_text(
        json.dumps(
            {
                "id": job.id,
                "title": title,
                "persona": "a developer who owns this page",
                "difficulty": "unknown",
                "seeded_issues": [],
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    config = AgentConfig(name="web", label="web app run")
    memory = FixMemory(base / "fix_memory.json", enabled=True)

    try:
        score, meta = await remediate_case(
            case_dir, run_dir, config, memory, on_event=job.emit
        )
        job.result = {"score": score.to_dict(), "meta": meta}
        job.status = "error" if meta.get("error") else "done"
        job.error = meta.get("error")
    except Exception as exc:  # noqa: BLE001 - surface any failure to the browser
        job.status = "error"
        job.error = f"{type(exc).__name__}: {exc}"
    finally:
        job.emit(
            {
                "kind": "status",
                "status": job.status,
                "error": job.error,
                "t": time.time(),
            }
        )


@app.post("/api/jobs")
async def create_job(payload: dict = Body(...)) -> JSONResponse:
    title, html = _resolve_source(payload)
    job = Job(id=uuid.uuid4().hex[:12], title=title)
    JOBS[job.id] = job
    asyncio.create_task(_run_job(job, title, html))
    return JSONResponse({"jobId": job.id, "title": title})


def _job_or_404(job_id: str) -> Job:
    job = JOBS.get(job_id)
    if job is None:
        raise HTTPException(404, "Unknown job")
    return job


@app.get("/api/jobs/{job_id}")
async def job_state(job_id: str) -> JSONResponse:
    job = _job_or_404(job_id)
    return JSONResponse(
        {
            "id": job.id,
            "title": job.title,
            "status": job.status,
            "error": job.error,
            "result": job.result,
            "eventCount": len(job.events),
        }
    )


@app.get("/api/jobs/{job_id}/stream")
async def job_stream(job_id: str) -> EventSourceResponse:
    """Server-sent events: the trajectory as it is being written."""
    job = _job_or_404(job_id)
    queue: asyncio.Queue = asyncio.Queue(maxsize=1000)
    # Replay what already happened so a late listener sees the whole run.
    for event in job.events:
        queue.put_nowait(event)
    job.listeners.append(queue)

    async def publisher():
        try:
            while True:
                if job.status in ("done", "error") and queue.empty():
                    yield {"event": "end", "data": json.dumps({"status": job.status})}
                    break
                try:
                    event = await asyncio.wait_for(queue.get(), timeout=15.0)
                except asyncio.TimeoutError:
                    yield {"event": "ping", "data": "{}"}
                    continue
                yield {"event": "message", "data": json.dumps(event, default=str)}
        finally:
            if queue in job.listeners:
                job.listeners.remove(queue)

    return EventSourceResponse(publisher())


@app.get("/api/jobs/{job_id}/file/{name}")
async def job_file(job_id: str, name: str) -> FileResponse:
    job = _job_or_404(job_id)
    if name not in ALLOWED_FILES:
        raise HTTPException(404, "Unknown artefact")
    root = job.run_dir if name != "input.html" else job.case_dir
    if root is None:
        raise HTTPException(404, "Job has produced no files yet")
    path = root / name
    if not path.exists():
        raise HTTPException(404, f"{name} not available yet")
    media = "image/png" if name.endswith(".png") else "text/html; charset=utf-8"
    return FileResponse(path, media_type=media)


# --------------------------------------------------------------------------- #
# The evaluation evidence, for the second tab
# --------------------------------------------------------------------------- #


@app.get("/api/evidence")
async def evidence() -> JSONResponse:
    configs = []
    for run_dir in sorted(RESULTS_DIR.iterdir()) if RESULTS_DIR.exists() else []:
        summary = run_dir / "summary.json"
        if not summary.exists() or run_dir.name.startswith("_"):
            continue
        payload = json.loads(summary.read_text(encoding="utf-8"))
        agg = payload["aggregate"]
        beyond_path = run_dir / "beyond.json"
        beyond = (
            json.loads(beyond_path.read_text(encoding="utf-8"))
            if beyond_path.exists()
            else None
        )
        configs.append(
            {
                "config": agg["config"],
                "label": agg.get("label", ""),
                "incomplete": agg.get("incomplete", False),
                "cases": agg.get("cases", 0),
                "usableFixRate": agg.get("usable_fix_rate", 0),
                "rawResolution": agg.get("raw_resolution_rate", 0),
                "nodesBefore": agg.get("corpus_nodes_before", 0),
                "nodesAfter": agg.get("corpus_nodes_after", 0),
                "safeCases": agg.get("safe_cases", 0),
                "meanDrift": agg.get("mean_pixel_drift", 0),
                "meanCost": agg.get("mean_cost_usd"),
                "beyond": (
                    {
                        "repaired": beyond["repaired"],
                        "total": beyond["defect_checks"],
                        "rate": beyond["repair_rate"],
                    }
                    if beyond
                    else None
                ),
                "perCase": [
                    {
                        "caseId": c["case_id"],
                        "before": c["nodes_before"],
                        "after": c["nodes_after"],
                        "usable": c["usable_fix_rate"],
                        "safe": c["safe"],
                        "drift": c["pixel_drift"],
                        "gates": c.get("gates", []),
                    }
                    for c in payload.get("cases", [])
                ],
            }
        )
    return JSONResponse(configs)


# --------------------------------------------------------------------------- #
# Project documentation, served to the in-app reader
# --------------------------------------------------------------------------- #

# Served from the real files rather than a copy, so the in-app reader can never
# drift from what is committed to the repository.
DOCS = {
    "readme": ("README", "The project: user, bottleneck, design, changelog, hot take", REPO_ROOT / "README.md"),
    "reproduction": ("Reproduction guide", "Setup, exact commands, versions, runtime and cost", REPO_ROOT / "REPRODUCTION.md"),
    "checklist": ("Submission checklist", "Every requirement mapped to its evidence, including the gaps", REPO_ROOT / "docs" / "submission-checklist.md"),
    "agents": ("Agent instructions", "Every prompt, generated from source", REPO_ROOT / "docs" / "agent-instructions.md"),
}


@app.get("/api/docs")
async def list_docs() -> JSONResponse:
    return JSONResponse(
        [
            {"id": key, "title": title, "blurb": blurb, "available": path.exists()}
            for key, (title, blurb, path) in DOCS.items()
        ]
    )


@app.get("/api/docs/{doc_id}")
async def read_doc(doc_id: str) -> JSONResponse:
    entry = DOCS.get(doc_id)
    if entry is None:
        raise HTTPException(404, f"Unknown document '{doc_id}'")
    title, blurb, path = entry
    if not path.exists():
        raise HTTPException(404, f"{title} has not been generated yet")
    return JSONResponse(
        {
            "id": doc_id,
            "title": title,
            "blurb": blurb,
            "markdown": path.read_text(encoding="utf-8"),
        }
    )


@app.get("/api/health")
async def health() -> JSONResponse:
    return JSONResponse(
        {
            "ok": True,
            "node": harness.NODE is not None,
            "cases": len(_load_corpus()),
            "activeJobs": sum(1 for j in JOBS.values() if j.status == "running"),
        }
    )


# If a static export of the Next app has been placed in web/, serve it too, so a
# single process can host the whole thing. In development the frontend runs on
# its own port and this mount simply does not exist.
if WEB_DIR.exists():
    app.mount("/", StaticFiles(directory=str(WEB_DIR), html=True), name="web")


def serve(host: str = "127.0.0.1", port: int = 8000, reload: bool = False) -> None:
    import uvicorn

    JOBS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"\n  Curbcut is running at http://{host}:{port}\n")
    uvicorn.run(
        "curbcut.server:app" if reload else app,
        host=host,
        port=port,
        reload=reload,
        log_level="warning",
    )
