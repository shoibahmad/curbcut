"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { ActivityStream } from "./ActivityStream";
import { CasePicker } from "./CasePicker";
import { ResultPanel } from "./ResultPanel";
import { SeverityBar } from "./SeverityBar";
import { StatTile } from "./StatTile";
import { ViolationList } from "./ViolationList";
import {
  ApiError,
  getCorpus,
  getJob,
  scanPage,
  startJob,
  streamJob,
  type PageSource,
} from "@/lib/api";
import type {
  CaseScore,
  CorpusCase,
  JobMeta,
  ScanResult,
  TrajectoryEvent,
} from "@/lib/types";

type Mode = "sample" | "paste";

function Step({
  index,
  title,
  children,
}: {
  index: number;
  title: string;
  children: React.ReactNode;
}) {
  return (
    <section aria-labelledby={`step-${index}`} className="mt-10 first:mt-0">
      <div className="mb-4 flex items-center gap-3">
        <span
          aria-hidden="true"
          className="flex h-6 w-6 items-center justify-center rounded-full border border-hairline bg-surface text-[12px] font-semibold text-ink-2"
        >
          {index}
        </span>
        <h2 id={`step-${index}`} className="text-[17px] font-semibold tracking-tight text-ink">
          {title}
        </h2>
      </div>
      {children}
    </section>
  );
}

function ErrorNote({ message }: { message: string }) {
  return (
    <p
      role="alert"
      className="rounded-lg border border-[color:var(--critical)] bg-surface px-3.5 py-2.5 text-[13px] text-ink"
    >
      {message}
    </p>
  );
}

export function Workbench() {
  const [mode, setMode] = useState<Mode>("sample");
  const [cases, setCases] = useState<CorpusCase[]>([]);
  const [loadingCases, setLoadingCases] = useState(true);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [html, setHtml] = useState("");
  const [pastedTitle, setPastedTitle] = useState("Pasted page");

  const [scan, setScan] = useState<ScanResult | null>(null);
  const [scanning, setScanning] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [jobId, setJobId] = useState<string | null>(null);
  const [events, setEvents] = useState<TrajectoryEvent[]>([]);
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<{ score: CaseScore; meta: JobMeta } | null>(null);
  const [elapsed, setElapsed] = useState(0);

  const unsubscribe = useRef<(() => void) | null>(null);
  const resultRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    getCorpus()
      .then(setCases)
      .catch((err) =>
        setError(err instanceof ApiError ? err.message : "Could not load the corpus."),
      )
      .finally(() => setLoadingCases(false));
    return () => unsubscribe.current?.();
  }, []);

  useEffect(() => {
    if (!running) return;
    const started = Date.now();
    const timer = setInterval(() => setElapsed(Math.floor((Date.now() - started) / 1000)), 1000);
    return () => clearInterval(timer);
  }, [running]);

  const source: PageSource | null =
    mode === "sample"
      ? selectedId
        ? { caseId: selectedId }
        : null
      : html.trim()
        ? { html, title: pastedTitle || "Pasted page" }
        : null;

  const resetDownstream = useCallback(() => {
    unsubscribe.current?.();
    unsubscribe.current = null;
    setJobId(null);
    setEvents([]);
    setResult(null);
    setRunning(false);
    setElapsed(0);
  }, []);

  async function handleScan() {
    if (!source) return;
    setScanning(true);
    setError(null);
    setScan(null);
    resetDownstream();
    try {
      setScan(await scanPage(source));
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "The scan failed.");
    } finally {
      setScanning(false);
    }
  }

  async function handleRun() {
    if (!source) return;
    setError(null);
    setEvents([]);
    setResult(null);
    setRunning(true);
    setElapsed(0);
    try {
      const { jobId: id } = await startJob(source);
      setJobId(id);
      unsubscribe.current = streamJob(id, {
        onEvent: (event) => setEvents((prev) => [...prev, event]),
        onEnd: async () => {
          try {
            const state = await getJob(id);
            if (state.result) setResult(state.result);
            if (state.error) setError(state.error);
          } catch {
            setError("The run finished but its result could not be loaded.");
          } finally {
            setRunning(false);
          }
        },
        onError: (message) => {
          setError(message);
          setRunning(false);
        },
      });
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Could not start the run.");
      setRunning(false);
    }
  }

  useEffect(() => {
    if (result) resultRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  }, [result]);

  const selectedTitle =
    mode === "sample"
      ? cases.find((c) => c.id === selectedId)?.title ?? null
      : html.trim()
        ? pastedTitle
        : null;

  const mm = Math.floor(elapsed / 60);
  const ss = String(elapsed % 60).padStart(2, "0");

  return (
    <div>
      <div className="mb-10 max-w-2xl">
        <h1 className="text-[28px] font-semibold leading-tight tracking-tight text-ink">
          Fix a page, and see what it cost you
        </h1>
        <p className="mt-2.5 text-[14.5px] leading-relaxed text-ink-2">
          Scanning is free and changes nothing. Repairing runs an agent that verifies
          its own work against the page you started with, and refuses to call a fix
          successful if it removed content, controls or layout to get there.
        </p>
      </div>

      {/* Step 1 ------------------------------------------------------- */}
      <Step index={1} title="Choose a page">
        <div
          className="mb-4 inline-flex gap-1 rounded-lg border border-hairline bg-surface p-1"
          role="group"
          aria-label="Page source"
        >
          {(
            [
              ["sample", "Sample pages"],
              ["paste", "Paste your own HTML"],
            ] as const
          ).map(([value, label]) => (
            <button
              key={value}
              type="button"
              aria-pressed={mode === value}
              onClick={() => {
                setMode(value);
                setScan(null);
                resetDownstream();
              }}
              className={
                mode === value
                  ? "rounded-md bg-accent px-3.5 py-1.5 text-[13px] font-semibold text-[color:var(--accent-ink)]"
                  : "rounded-md px-3.5 py-1.5 text-[13px] font-medium text-ink-2 hover:bg-surface-2 hover:text-ink"
              }
            >
              {label}
            </button>
          ))}
        </div>

        {mode === "sample" ? (
          <>
            <p className="mb-3 text-[13px] text-ink-2">
              Twelve pages written for this project, each carrying defects that occur in
              real production code.
            </p>
            <CasePicker
              cases={cases}
              loading={loadingCases}
              selectedId={selectedId}
              onSelect={(id) => {
                setSelectedId(id);
                setScan(null);
                resetDownstream();
              }}
            />
          </>
        ) : (
          <div className="space-y-3">
            <div>
              <label htmlFor="html-input" className="mb-1.5 block text-[13px] font-semibold text-ink">
                Paste a complete HTML document
              </label>
              <p id="paste-hint" className="mb-2 text-[12.5px] text-ink-2">
                It is rendered in a headless browser on your own machine. Nothing is
                uploaded anywhere else.
              </p>
              <textarea
                id="html-input"
                value={html}
                onChange={(event) => {
                  setHtml(event.target.value);
                  setScan(null);
                  resetDownstream();
                }}
                rows={12}
                spellCheck={false}
                aria-describedby="paste-hint"
                placeholder={"<!doctype html>\n<html lang=\"en\">\n  …"}
                className="w-full rounded-xl border border-hairline bg-surface p-3.5 font-mono text-[12.5px] leading-relaxed text-ink placeholder:text-ink-2"
              />
            </div>
            <div>
              <label htmlFor="title-input" className="mb-1.5 block text-[13px] font-semibold text-ink">
                Name this page
              </label>
              <input
                id="title-input"
                type="text"
                value={pastedTitle}
                autoComplete="off"
                onChange={(event) => setPastedTitle(event.target.value)}
                className="w-full max-w-sm rounded-lg border border-hairline bg-surface px-3 py-2 text-[13.5px] text-ink"
              />
            </div>
          </div>
        )}

        <div className="mt-5 flex flex-wrap items-center gap-3">
          <button
            type="button"
            onClick={handleScan}
            disabled={!source || scanning}
            className="flex items-center gap-2 rounded-lg bg-accent px-4 py-2.5 text-[13.5px] font-semibold text-[color:var(--accent-ink)] hover:bg-accent-hover disabled:cursor-not-allowed disabled:opacity-45"
          >
            {scanning ? (
              <span className="spin h-3.5 w-3.5 rounded-full border-2 border-current border-t-transparent" aria-hidden="true" />
            ) : null}
            {scanning ? "Scanning…" : "Scan for violations"}
            <span className="font-normal">free · no model</span>
          </button>
          <p role="status" className="text-[12.5px] text-ink-2">
            {selectedTitle ? `Selected: ${selectedTitle}` : "No page selected yet."}
          </p>
        </div>

        {error && !running ? (
          <div className="mt-3">
            <ErrorNote message={error} />
          </div>
        ) : null}
      </Step>

      {/* Step 2 ------------------------------------------------------- */}
      {scan ? (
        <Step index={2} title="What the scanner found">
          <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
            <StatTile
              label="Failing elements"
              value={<span className="tabular">{scan.nodeCount}</span>}
              note={`across ${scan.ruleCount} rules`}
              tone={scan.nodeCount > 0 ? "critical" : "good"}
            />
            <StatTile
              label="Severity score"
              value={<span className="tabular">{scan.weightedSeverity}</span>}
              note="critical counts 10×, minor 1×"
            />
            <StatTile
              label="Words on the page"
              value={<span className="tabular">{scan.words}</span>}
              note="the fix must keep them"
            />
            <StatTile
              label="Needs human review"
              value={<span className="tabular">{scan.incomplete.length}</span>}
              note={scan.incomplete.slice(0, 2).join(", ") || "none flagged"}
            />
          </div>

          {scan.nodeCount > 0 ? (
            <div className="mt-5 rounded-xl border border-hairline bg-surface p-4">
              <h3 className="mb-3 text-[13px] font-semibold uppercase tracking-[0.06em] text-ink-2">
                Severity breakdown
              </h3>
              <SeverityBar counts={scan.impactCounts} />
            </div>
          ) : null}

          <div className="mt-5">
            <ViolationList violations={scan.violations} />
          </div>
        </Step>
      ) : null}

      {/* Step 3 ------------------------------------------------------- */}
      {scan && scan.nodeCount > 0 ? (
        <Step index={3} title="Repair it">
          {!jobId ? (
            <div>
              <p className="mb-4 max-w-2xl text-[13.5px] leading-relaxed text-ink-2">
                The agent reads the page, repairs it, then calls a verification tool that
                re-runs axe-core and re-renders the page in a browser. It does not mark
                its own homework: the gates come from that fresh measurement, compared
                against the page as it was before it started.
              </p>
              <button
                type="button"
                onClick={handleRun}
                className="rounded-lg bg-accent px-4 py-2.5 text-[13.5px] font-semibold text-[color:var(--accent-ink)] hover:bg-accent-hover"
              >
                Repair with the agent{" "}
                <span className="font-normal">~3–7 min · ~$0.50</span>
              </button>
            </div>
          ) : (
            <div className="rounded-xl border border-hairline bg-surface p-4">
              <div className="mb-3 flex items-center gap-3 border-b border-hairline pb-3">
                {running ? (
                  <span
                    className="spin h-4 w-4 shrink-0 rounded-full border-2 border-accent border-t-transparent"
                    aria-hidden="true"
                  />
                ) : (
                  <span className="h-4 w-4 shrink-0 rounded-full bg-[color:var(--good)]" aria-hidden="true" />
                )}
                <p role="status" className="flex-1 text-[13.5px] font-medium text-ink">
                  {running ? "Agent is working on the page…" : "Run finished"}
                </p>
                <span className="tabular text-[12.5px] text-ink-2">
                  {mm}:{ss}
                </span>
              </div>
              <ActivityStream events={events} running={running} />
            </div>
          )}
          {error && running === false && jobId ? (
            <div className="mt-3">
              <ErrorNote message={error} />
            </div>
          ) : null}
        </Step>
      ) : null}

      {/* Step 4 ------------------------------------------------------- */}
      {result && jobId ? (
        <div ref={resultRef}>
          <Step index={4} title="The verdict">
            <ResultPanel jobId={jobId} score={result.score} meta={result.meta} />
          </Step>
        </div>
      ) : null}
    </div>
  );
}
