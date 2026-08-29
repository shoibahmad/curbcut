import type { ImpactCounts } from "@/lib/types";

const ORDER = [
  { key: "critical", label: "Critical", token: "var(--critical)" },
  { key: "serious", label: "Serious", token: "var(--serious)" },
  { key: "moderate", label: "Moderate", token: "var(--warning)" },
  { key: "minor", label: "Minor", token: "var(--muted)" },
] as const;

/**
 * Severity is a *state*, so it wears the fixed status palette rather than
 * categorical series colours.
 *
 * Two rules from the palette matter here. Status colours on the light surface
 * run below 3:1 (warning is 1.79:1), so they tint marks only and never carry a
 * word: every segment is restated in the legend as swatch + name + count. And
 * segments are separated by a 2px surface gap rather than a border, so adjacent
 * fills stay distinguishable without adding ink.
 */
export function SeverityBar({ counts }: { counts: ImpactCounts }) {
  const rows = ORDER.map((row) => ({
    ...row,
    value: counts[row.key] ?? 0,
  })).filter((row) => row.value > 0);

  const total = rows.reduce((sum, row) => sum + row.value, 0);
  if (total === 0) return null;

  return (
    <div>
      <div
        className="flex h-2.5 w-full gap-[2px] overflow-hidden rounded-full bg-surface-2"
        role="img"
        aria-label={
          "Severity breakdown: " +
          rows.map((r) => `${r.value} ${r.label.toLowerCase()}`).join(", ")
        }
      >
        {rows.map((row) => (
          <span
            key={row.key}
            style={{
              backgroundColor: row.token,
              flexGrow: row.value,
              flexBasis: 0,
            }}
            className="first:rounded-l-full last:rounded-r-full"
          />
        ))}
      </div>

      <ul className="mt-2.5 flex flex-wrap gap-x-4 gap-y-1.5">
        {rows.map((row) => (
          <li key={row.key} className="flex items-center gap-1.5 text-[12.5px]">
            <span
              aria-hidden="true"
              style={{ backgroundColor: row.token }}
              className="h-2.5 w-2.5 shrink-0 rounded-[3px]"
            />
            <span className="text-ink-2">{row.label}</span>
            <span className="tabular font-semibold text-ink">{row.value}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
