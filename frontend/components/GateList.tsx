import type { Gate } from "@/lib/types";

const GATE_COPY: Record<string, string> = {
  content_preserved: "Content preserved",
  affordances_preserved: "Links, media and controls preserved",
  no_new_violations: "No new violations introduced",
  visually_faithful: "Page still looks the same",
  made_progress: "Violations actually resolved",
  completed: "Run completed",
};

function CheckIcon() {
  return (
    <svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true" focusable="false">
      <path
        d="M3.5 8.5l3 3 6-7"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}

function CrossIcon() {
  return (
    <svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true" focusable="false">
      <path
        d="M4 4l8 8M12 4l-8 8"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
      />
    </svg>
  );
}

/**
 * Status is carried by an icon, a word and a colour together — never colour
 * alone. That is the palette's own rule for status tokens, and it is also the
 * standard this tool exists to enforce, so the UI has to keep it.
 */
export function GateList({ gates }: { gates: Gate[] }) {
  return (
    <ul className="divide-y divide-[color:var(--border)] overflow-hidden rounded-xl border border-hairline bg-surface">
      {gates.map((gate) => (
        <li key={gate.name} className="flex items-start gap-3 px-4 py-3">
          <span
            className={
              gate.passed
                ? "mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-[color:var(--good)]"
                : "mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-[color:var(--critical)]"
            }
          >
            {gate.passed ? <CheckIcon /> : <CrossIcon />}
          </span>
          <div className="min-w-0">
            <p className="text-[13.5px] font-semibold text-ink">
              {GATE_COPY[gate.name] ?? gate.name}{" "}
              <span
                className={
                  gate.passed
                    ? "font-medium text-[color:var(--success-text)]"
                    : "font-medium text-[color:var(--critical)]"
                }
              >
                — {gate.passed ? "passed" : "failed"}
              </span>
            </p>
            <p className="mt-0.5 text-[12.5px] leading-snug text-ink-2">
              {gate.detail}
            </p>
          </div>
        </li>
      ))}
    </ul>
  );
}
