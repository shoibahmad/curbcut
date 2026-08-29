import type { ReactNode } from "react";

interface StatTileProps {
  label: string;
  value: ReactNode;
  /** Short qualifier under the number: "of 219", "0 introduced". */
  note?: string;
  tone?: "neutral" | "good" | "critical";
}

/**
 * A single number is not a chart — it is a stat tile. Values use the default
 * proportional figures (tabular figures are reserved for columns that must align
 * vertically), and tone is a text-colour choice on the note only: the value
 * itself stays in primary ink so meaning never rests on colour.
 */
export function StatTile({ label, value, note, tone = "neutral" }: StatTileProps) {
  const noteTone =
    tone === "good"
      ? "text-[color:var(--success-text)]"
      : tone === "critical"
        ? "text-[color:var(--critical)]"
        : "text-ink-2";

  return (
    <div className="rounded-xl border border-hairline bg-surface p-4">
      <div className="text-[26px] font-semibold leading-none tracking-tight text-ink">
        {value}
      </div>
      <div className="mt-2 text-[11px] font-medium uppercase tracking-[0.06em] text-ink-2">
        {label}
      </div>
      {note ? <div className={`mt-1 text-[12.5px] ${noteTone}`}>{note}</div> : null}
    </div>
  );
}
