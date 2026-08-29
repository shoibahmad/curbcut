"use client";

import type { CorpusCase } from "@/lib/types";

interface CasePickerProps {
  cases: CorpusCase[];
  loading: boolean;
  selectedId: string | null;
  onSelect: (id: string) => void;
}

function DifficultyChip({ difficulty }: { difficulty: string }) {
  const hard = difficulty === "hard";
  // The status colour is a dot, never the word. Critical red on the selected
  // card's accent wash measures 4.25:1 — our own scanner caught it here.
  return (
    <span className="inline-flex shrink-0 items-center gap-1.5 rounded-full border border-hairline px-2 py-0.5 text-[10.5px] font-semibold uppercase tracking-wide text-ink-2">
      {hard ? (
        <span
          aria-hidden="true"
          className="h-1.5 w-1.5 rounded-full bg-[color:var(--critical)]"
        />
      ) : null}
      {difficulty}
    </span>
  );
}

export function CasePicker({
  cases,
  loading,
  selectedId,
  onSelect,
}: CasePickerProps) {
  if (loading) {
    return (
      <ul className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {Array.from({ length: 6 }).map((_, index) => (
          <li
            key={index}
            aria-hidden="true"
            className="h-[132px] animate-pulse rounded-xl border border-hairline bg-surface-2"
          />
        ))}
      </ul>
    );
  }

  return (
    <ul className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
      {cases.map((item) => {
        const selected = item.id === selectedId;
        return (
          <li key={item.id}>
            <button
              type="button"
              onClick={() => onSelect(item.id)}
              // The pressed state is what a screen reader announces; the ring is
              // only its visual echo.
              aria-pressed={selected}
              className={
                "flex h-full w-full flex-col items-start gap-2 rounded-xl border p-4 text-left transition-colors " +
                (selected
                  ? "border-accent bg-accent-wash"
                  : "border-hairline bg-surface hover:border-hairline-strong hover:bg-surface-2")
              }
            >
              <span className="flex w-full items-start justify-between gap-2">
                <span className="text-[13.5px] font-semibold leading-snug text-ink">
                  {item.title}
                </span>
                <DifficultyChip difficulty={item.difficulty} />
              </span>

              <span className="text-[12px] leading-snug text-ink-2">
                {item.persona}
              </span>

              {item.counts ? (
                <span className="mt-auto flex items-baseline gap-1.5 pt-1">
                  <span className="tabular text-[17px] font-semibold text-ink">
                    {item.counts.nodes}
                  </span>
                  <span className="text-[12px] text-ink-2">
                    failing elements · {item.counts.rules} rules
                  </span>
                </span>
              ) : (
                <span className="mt-auto pt-1 text-[12px] text-ink-2">
                  not yet scanned
                </span>
              )}
            </button>
          </li>
        );
      })}
    </ul>
  );
}
