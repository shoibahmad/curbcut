"use client";

import type { TrajectoryEvent } from "@/lib/types";

const TOOL_COPY: Record<string, string> = {
  "mcp__curbcut__scan_page": "Scanned the page",
  "mcp__curbcut__verify_fix": "Verified against the original",
  "mcp__curbcut__recall_fixes": "Checked memory for techniques that already worked",
  "mcp__curbcut__record_fix": "Recorded a technique for later pages",
  Read: "Read the page",
  Edit: "Edited the markup",
  Write: "Rewrote the file",
  Glob: "Looked for files",
  Grep: "Searched the markup",
  Task: "Asked the reviewer subagent",
  Agent: "Asked the reviewer subagent",
};

interface Row {
  key: string;
  kind: "tool" | "verify" | "note" | "start" | "done";
  title: string;
  detail?: string;
  passed?: boolean;
}

/** Pull the headline numbers out of a verify_fix tool response. */
function summariseVerification(text: string): { title: string; detail: string; passed: boolean } {
  const round = /VERIFICATION #(\d+)/.exec(text)?.[1] ?? "";
  const violations = /Violations: (\d+) -> (\d+)/.exec(text);
  const failed = [...text.matchAll(/\[FAIL\] (\w+): ([^\n]+)/g)];
  const passed = failed.length === 0;

  const counts = violations
    ? `${violations[1]} → ${violations[2]} violations`
    : "measured";

  return {
    title: `Verification ${round ? `#${round}` : ""} — ${passed ? "all gates passed" : `${failed.length} gate${failed.length > 1 ? "s" : ""} failed`}`,
    detail: passed
      ? counts
      : `${counts}. ${failed.map((m) => `${m[1]}: ${m[2].trim()}`).join(" · ")}`,
    passed,
  };
}

function toRows(events: TrajectoryEvent[]): Row[] {
  const rows: Row[] = [];

  events.forEach((event, index) => {
    const key = `${index}-${event.kind}`;

    if (event.kind === "baseline_scan") {
      rows.push({
        key,
        kind: "start",
        title: `Starting state: ${event.nodes ?? 0} failing elements`,
        detail: (event.rules as string[] | undefined)?.join(", "),
      });
      return;
    }

    if (event.kind === "tool_use" && event.tool) {
      // The verification result is rendered from its response, not its call.
      if (event.tool === "mcp__curbcut__verify_fix") return;
      const label = TOOL_COPY[event.tool] ?? event.tool;
      let detail: string | undefined;
      if (event.tool === "Edit") {
        const input = event.input as { old_string?: string } | undefined;
        detail = input?.old_string?.trim().slice(0, 110);
      } else if (event.tool === "mcp__curbcut__record_fix") {
        const input = event.input as { rule?: string; worked?: boolean } | undefined;
        detail = input?.rule
          ? `${input.rule} — ${input.worked === false ? "dead end" : "worked"}`
          : undefined;
      }
      rows.push({ key, kind: "tool", title: label, detail });
      return;
    }

    if (event.kind === "tool_result" && typeof event.text === "string") {
      if (event.text.includes("VERIFICATION #")) {
        const summary = summariseVerification(event.text);
        rows.push({ key, kind: "verify", ...summary });
      }
      return;
    }

    if (event.kind === "result") {
      rows.push({
        key,
        kind: "done",
        title: "Run finished",
        detail: [
          event.turns ? `${event.turns} turns` : null,
          typeof event.cost_usd === "number" ? `$${event.cost_usd.toFixed(3)}` : null,
        ]
          .filter(Boolean)
          .join(" · "),
      });
      return;
    }

    if (event.kind === "exception") {
      rows.push({ key, kind: "verify", title: "The run failed", detail: event.error, passed: false });
    }
  });

  return rows;
}

function Dot({ row }: { row: Row }) {
  // Every row in this list is a step that has already finished — the event only
  // exists because the tool returned. So a completed step reads as done (filled
  // green), a failed gate reads as failed (red), and only the trailing
  // in-progress marker is hollow.
  const tone =
    row.kind === "verify" && row.passed === false
      ? "bg-[color:var(--critical)]"
      : "bg-[color:var(--good)]";
  return <span className={`mt-1.5 h-2.5 w-2.5 shrink-0 rounded-full ${tone}`} aria-hidden="true" />;
}

function PendingDot() {
  return (
    <span
      className="spin mt-1.5 h-2.5 w-2.5 shrink-0 rounded-full border-2 border-accent border-t-transparent"
      aria-hidden="true"
    />
  );
}

export function ActivityStream({
  events,
  running = false,
}: {
  events: TrajectoryEvent[];
  running?: boolean;
}) {
  const rows = toRows(events);

  if (rows.length === 0) {
    return (
      <p className="px-1 py-3 text-[13px] text-ink-2">
        Waiting for the agent to start…
      </p>
    );
  }

  return (
    <ol
      // role=log keeps a screen reader informed as steps arrive without
      // interrupting whatever the user is reading.
      role="log"
      aria-live="polite"
      aria-relevant="additions"
      className="relative space-y-0"
    >
      {rows.map((row, index) => (
        <li key={row.key} className="rise flex gap-3 py-2">
          <div className="flex flex-col items-center">
            <Dot row={row} />
            {index < rows.length - 1 || running ? (
              <span
                aria-hidden="true"
                className="mt-1 w-px flex-1 bg-[color:var(--grid)]"
              />
            ) : null}
          </div>
          <div className="min-w-0 pb-1">
            <p
              className={
                row.kind === "verify"
                  ? "text-[13.5px] font-semibold text-ink"
                  : "text-[13.5px] text-ink"
              }
            >
              {row.title}
            </p>
            {row.detail ? (
              <p className="mt-0.5 break-words font-mono text-[11.5px] leading-snug text-ink-2">
                {row.detail}
              </p>
            ) : null}
          </div>
        </li>
      ))}

      {running ? (
        <li className="flex gap-3 py-2">
          <div className="flex flex-col items-center">
            <PendingDot />
          </div>
          <p className="text-[13.5px] text-ink-2">Working…</p>
        </li>
      ) : null}
    </ol>
  );
}
