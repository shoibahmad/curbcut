import type { ReactNode } from "react";

/**
 * Connectors live *inside* the <li> they follow, never as siblings of it.
 *
 * The first version put them directly in the <ol>, which breaks list semantics —
 * and our own scanner caught it, reporting the same `list` violation this
 * project seeds deliberately in `10-careers-list`. A list may only contain list
 * items; decoration belongs to the item it decorates.
 */
function Connector({ tone = "neutral", label }: { tone?: "neutral" | "retry"; label?: ReactNode }) {
  const colour = tone === "retry" ? "text-[color:var(--critical)]" : "text-[color:var(--rule)]";
  return (
    <div className="mt-3 flex items-start gap-2">
      <svg
        viewBox="0 0 12 26"
        width="12"
        height="26"
        aria-hidden="true"
        focusable="false"
        className={`shrink-0 ${colour}`}
      >
        <path
          d="M6 0v19"
          stroke="currentColor"
          strokeWidth="1.5"
          strokeDasharray={tone === "retry" ? "3 3" : undefined}
        />
        <path
          d="M2 17l4 5 4-5"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.5"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      </svg>
      {label ? <span className="pt-0.5 text-[12.5px] leading-snug text-ink-2">{label}</span> : null}
    </div>
  );
}

function Stage({
  step,
  title,
  kind,
  children,
  connector,
}: {
  step: number;
  title: string;
  kind: "measure" | "agent" | "output";
  children: ReactNode;
  connector?: ReactNode;
}) {
  const accent =
    kind === "agent"
      ? "border-l-accent"
      : kind === "output"
        ? "border-l-[color:var(--good)]"
        : "border-l-[color:var(--rule)]";

  return (
    <li>
      <div className={`rounded-xl border border-hairline border-l-2 ${accent} bg-surface p-4`}>
        <div className="mb-1.5 flex items-baseline gap-2.5">
          <span className="tabular text-[11px] font-semibold text-ink-2">
            {String(step).padStart(2, "0")}
          </span>
          <h3 className="text-[14.5px] font-semibold text-ink">{title}</h3>
        </div>
        <div className="text-[13px] leading-relaxed text-ink-2">{children}</div>
      </div>
      {connector}
    </li>
  );
}

export function WorkflowDiagram() {
  return (
    <ol className="space-y-3">
      <Stage step={1} title="Snapshot the page, untouched" kind="measure" connector={<Connector />}>
        axe-core over the rendered DOM, a full-page screenshot, and a fingerprint of
        what the page lets a person reach or do — every link target, media source,
        form field and leaf-control label.{" "}
        <strong className="text-ink">Every later claim is measured against this.</strong>
      </Stage>

      <Stage step={2} title="The remediator agent works on a copy" kind="agent" connector={<Connector />}>
        It never edits your page. It is given one writable file in a sandboxed
        directory, no shell and no network, and four tools:
        <ul className="mt-2 space-y-1 pl-4">
          <li className="list-disc">
            <code className="font-mono text-[12px] text-ink">recall_fixes</code> — what
            worked, and what failed, on earlier pages
          </li>
          <li className="list-disc">
            <code className="font-mono text-[12px] text-ink">scan_page</code> — the same
            scanner it will be judged by
          </li>
          <li className="list-disc">
            <code className="font-mono text-[12px] text-ink">verify_fix</code> — the
            independent verdict
          </li>
          <li className="list-disc">
            <code className="font-mono text-[12px] text-ink">record_fix</code> — carry the
            lesson forward
          </li>
        </ul>
      </Stage>

      <Stage
        step={3}
        title="Verification it cannot argue with"
        kind="measure"
        connector={
          <Connector
            tone="retry"
            label={
              <>
                <strong className="text-ink">If a gate fails</strong>, the agent repairs the
                regression and verifies again — it does not revert, which would discard the
                fixes that worked.
              </>
            }
          />
        }
      >
        <code className="font-mono text-[12px] text-ink">verify_fix</code> is not the
        agent reflecting on its work. It re-runs Chromium and axe-core, re-screenshots
        the page, pixel-diffs it against the before image, and returns four harm gates
        computed in the scorer. The agent sees the same verdict the final score uses.
      </Stage>

      <Stage step={4} title="The reviewer subagent judges what no scanner can" kind="agent" connector={<Connector />}>
        A separate agent with read-only tools checks alt-text quality, whether control
        names describe the <em>action</em> rather than the icon, whether a declared role
        carries its full contract, and whether anything was hidden rather than fixed. On
        the first page of the run it caught that restructuring the cards had shrunk the
        clickable area from the whole card to the heading text — a regression every
        deterministic gate passed, because the link target survived.
      </Stage>

      <Stage step={5} title="Measure again, with the same code" kind="measure" connector={<Connector />}>
        The final score is computed by the runner from a fresh scan, never from anything
        the agent reported about itself.
      </Stage>

      <Stage step={6} title="What the developer receives" kind="output">
        The repaired HTML, a gate verdict, before/after/diff screenshots, a rule-by-rule
        table mapped to WCAG success criteria, the reviewable diff, and an honest list of
        what could not be fixed automatically. Nothing is deployed or committed — a
        person merges it.
      </Stage>
    </ol>
  );
}
