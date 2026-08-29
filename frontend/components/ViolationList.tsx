import type { Impact, Violation } from "@/lib/types";

const IMPACT_TOKEN: Record<Impact, string> = {
  critical: "var(--critical)",
  serious: "var(--serious)",
  moderate: "var(--warning)",
  minor: "var(--muted)",
};

const IMPACT_ORDER: Impact[] = ["critical", "serious", "moderate", "minor"];

function ImpactChip({ impact }: { impact: Impact | null }) {
  const value = impact ?? "minor";
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-hairline px-2 py-0.5 text-[11px] font-medium text-ink-2">
      <span
        aria-hidden="true"
        style={{ backgroundColor: IMPACT_TOKEN[value] }}
        className="h-2 w-2 rounded-full"
      />
      {value}
    </span>
  );
}

/**
 * Violations grouped by rule, worst first. Each row names the WCAG criterion it
 * breaches, because "image-alt" means nothing to someone who has not memorised
 * axe's rule ids and "1.1.1 Non-text Content" is what an auditor will ask about.
 */
export function ViolationList({ violations }: { violations: Violation[] }) {
  if (violations.length === 0) {
    return (
      <p className="rounded-xl border border-hairline bg-surface px-4 py-6 text-center text-[13.5px] text-ink-2">
        No WCAG 2.1 A/AA violations detected on this page.
      </p>
    );
  }

  const sorted = [...violations].sort((a, b) => {
    const ai = IMPACT_ORDER.indexOf((a.impact ?? "minor") as Impact);
    const bi = IMPACT_ORDER.indexOf((b.impact ?? "minor") as Impact);
    return ai - bi || b.nodeCount - a.nodeCount;
  });

  return (
    <ul className="space-y-2">
      {sorted.map((violation) => (
        <li
          key={violation.id}
          className="overflow-hidden rounded-xl border border-hairline bg-surface"
        >
          <details className="group">
            <summary className="flex cursor-pointer list-none items-center gap-3 px-4 py-3 hover:bg-surface-2">
              <ImpactChip impact={violation.impact} />
              <span className="min-w-0 flex-1">
                <span className="block truncate text-[13.5px] font-semibold text-ink">
                  {violation.help}
                </span>
                <span className="mt-0.5 block font-mono text-[11.5px] text-ink-2">
                  {violation.id}
                  {violation.wcag.length ? ` · ${violation.wcag.join(", ")}` : ""}
                </span>
              </span>
              <span className="tabular shrink-0 rounded-md bg-surface-2 px-2 py-1 text-[12px] font-semibold text-ink">
                {violation.nodeCount}
              </span>
              <svg
                viewBox="0 0 16 16"
                width="14"
                height="14"
                aria-hidden="true"
                focusable="false"
                className="shrink-0 text-ink-2 transition-transform group-open:rotate-90"
              >
                <path
                  d="M6 3.5L10.5 8 6 12.5"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                />
              </svg>
            </summary>

            <div className="border-t border-hairline bg-plane px-4 py-3">
              <p className="text-[12.5px] text-ink-2">{violation.description}</p>
              <ul className="mt-3 space-y-2.5">
                {violation.nodes.map((node, index) => (
                  <li key={index}>
                    <p className="font-mono text-[11.5px] text-ink">
                      {node.target.join(" ")}
                    </p>
                    <pre className="mt-1 overflow-x-auto rounded-lg border border-hairline bg-surface p-2.5 font-mono text-[11px] leading-relaxed text-ink-2">
                      {node.html}
                    </pre>
                  </li>
                ))}
                {violation.nodeCount > violation.nodes.length ? (
                  <li className="text-[12px] text-ink-2">
                    …and {violation.nodeCount - violation.nodes.length} more element
                    {violation.nodeCount - violation.nodes.length > 1 ? "s" : ""} failing
                    the same rule.
                  </li>
                ) : null}
              </ul>
            </div>
          </details>
        </li>
      ))}
    </ul>
  );
}
