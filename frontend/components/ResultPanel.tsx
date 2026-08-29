"use client";

import { useState } from "react";
import { GateList } from "./GateList";
import { StatTile } from "./StatTile";
import { jobFileUrl } from "@/lib/api";
import type { CaseScore, JobMeta } from "@/lib/types";

interface ResultPanelProps {
  jobId: string;
  score: CaseScore;
  meta: JobMeta;
}

export function ResultPanel({ jobId, score, meta }: ResultPanelProps) {
  const [view, setView] = useState<"after" | "before" | "diff">("after");

  const shippable = score.safe;
  const views = [
    { id: "before", label: "Before" },
    { id: "after", label: "After" },
    { id: "diff", label: "Pixel diff" },
  ] as const;

  const alt =
    view === "before"
      ? "Full-page screenshot of the page before remediation"
      : view === "after"
        ? "Full-page screenshot of the page after remediation"
        : "Pixel difference between the before and after screenshots, with changed pixels highlighted";

  return (
    <div className="space-y-6">
      <div
        className={
          "flex items-start gap-3 rounded-xl border p-4 " +
          (shippable
            ? "border-[color:var(--good)] bg-surface"
            : "border-[color:var(--critical)] bg-surface")
        }
      >
        <span
          className={
            shippable
              ? "mt-0.5 text-[color:var(--good)]"
              : "mt-0.5 text-[color:var(--critical)]"
          }
        >
          {shippable ? (
            <svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true" focusable="false">
              <path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          ) : (
            <svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true" focusable="false">
              <path d="M10 3v9M10 15.5v1.5" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" />
            </svg>
          )}
        </span>
        <div>
          <p className="text-[15px] font-semibold text-ink">
            {shippable
              ? "Shippable — nothing was lost repairing this page"
              : "Do not ship — a harm gate failed"}
          </p>
          <p className="mt-0.5 text-[13px] text-ink-2">
            {shippable
              ? "Every gate passed against the page as it was before the agent touched it."
              : "The violation count may have improved, but the fix removed or broke something. The gate detail is below."}
          </p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        <StatTile
          label="Failing elements"
          value={
            <span className="tabular">
              {score.nodes_before} → {score.nodes_after}
            </span>
          }
          note={`${score.resolved_nodes} resolved`}
          tone={score.nodes_after === 0 ? "good" : "neutral"}
        />
        <StatTile
          label="Usable fix rate"
          value={`${Math.round(score.usable_fix_rate * 100)}%`}
          note={shippable ? "gates passed" : "zeroed by a gate"}
          tone={shippable ? "good" : "critical"}
        />
        <StatTile
          label="Visual drift"
          value={`${score.pixel_drift.toFixed(2)}%`}
          note={`height ${score.height_delta >= 0 ? "+" : ""}${score.height_delta.toFixed(1)}%`}
        />
        <StatTile
          label="Cost"
          value={meta.cost_usd !== null ? `$${meta.cost_usd.toFixed(3)}` : "—"}
          note={[
            meta.turns ? `${meta.turns} turns` : null,
            meta.verify_calls ? `${meta.verify_calls} verifications` : null,
          ]
            .filter(Boolean)
            .join(" · ")}
        />
      </div>

      <section aria-labelledby="h-gates">
        <h3 id="h-gates" className="mb-2 text-[13px] font-semibold uppercase tracking-[0.06em] text-ink-2">
          Harm gates
        </h3>
        <GateList gates={score.gates} />
      </section>

      <section aria-labelledby="h-shots">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-3">
          <h3 id="h-shots" className="text-[13px] font-semibold uppercase tracking-[0.06em] text-ink-2">
            Rendered page
          </h3>
          <div className="flex gap-1 rounded-lg border border-hairline bg-surface p-1" role="group" aria-label="Screenshot view">
            {views.map((option) => (
              <button
                key={option.id}
                type="button"
                onClick={() => setView(option.id)}
                aria-pressed={view === option.id}
                className={
                  view === option.id
                    ? "rounded-md bg-accent px-3 py-1 text-[12.5px] font-semibold text-[color:var(--accent-ink)]"
                    : "rounded-md px-3 py-1 text-[12.5px] font-medium text-ink-2 hover:bg-surface-2 hover:text-ink"
                }
              >
                {option.label}
              </button>
            ))}
          </div>
        </div>
        <div className="max-h-[520px] overflow-auto rounded-xl border border-hairline bg-surface p-2">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={jobFileUrl(jobId, `${view}.png`)}
            alt={alt}
            className="w-full rounded-lg"
          />
        </div>
      </section>

      {meta.summary ? (
        <section aria-labelledby="h-note">
          <h3 id="h-note" className="mb-2 text-[13px] font-semibold uppercase tracking-[0.06em] text-ink-2">
            What the agent says it did
          </h3>
          <div className="rounded-xl border-l-2 border-accent bg-surface px-4 py-3 text-[13.5px] leading-relaxed text-ink">
            {meta.summary.split("\n\n").slice(0, 4).map((para, index) => (
              <p key={index} className={index > 0 ? "mt-2.5" : undefined}>
                {para}
              </p>
            ))}
          </div>
        </section>
      ) : null}

      <div className="flex flex-wrap gap-2">
        <a
          href={jobFileUrl(jobId, "output.html")}
          download="repaired.html"
          className="rounded-lg bg-accent px-4 py-2.5 text-[13.5px] font-semibold text-[color:var(--accent-ink)] no-underline hover:bg-accent-hover"
        >
          Download the repaired HTML
        </a>
        <a
          href={jobFileUrl(jobId, "input.html")}
          download="original.html"
          className="rounded-lg border border-hairline bg-surface px-4 py-2.5 text-[13.5px] font-semibold text-ink no-underline hover:border-hairline-strong"
        >
          Download the original
        </a>
      </div>
    </div>
  );
}
