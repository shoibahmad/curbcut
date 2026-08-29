"use client";

import { useEffect, useState } from "react";
import { ApiError, getEvidence } from "@/lib/api";
import type { EvidenceConfig } from "@/lib/types";

const pct = (value: number) => `${(value * 100).toFixed(1)}%`;

function IncompleteChip() {
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-hairline px-2 py-0.5 text-[10.5px] font-semibold uppercase tracking-wide text-ink-2">
      <span
        aria-hidden="true"
        className="h-1.5 w-1.5 rounded-full bg-[color:var(--warning)]"
      />
      incomplete
    </span>
  );
}

export function Evidence() {
  const [configs, setConfigs] = useState<EvidenceConfig[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [open, setOpen] = useState<string | null>(null);

  useEffect(() => {
    getEvidence()
      .then(setConfigs)
      .catch((err) =>
        setError(
          err instanceof ApiError ? err.message : "Could not load the results.",
        ),
      );
  }, []);

  if (error) {
    return (
      <p role="alert" className="rounded-lg border border-[color:var(--critical)] bg-surface px-3.5 py-2.5 text-[13px] text-ink">
        {error}
      </p>
    );
  }

  if (!configs) {
    return (
      <p role="status" className="text-[13.5px] text-ink-2">
        Loading results…
      </p>
    );
  }

  const complete = configs.filter((c) => !c.incomplete);

  return (
    <div className="space-y-8">
      <div className="overflow-x-auto rounded-xl border border-hairline bg-surface">
        <table className="w-full border-collapse text-[13px]">
          <caption className="px-4 py-3 text-left text-[12.5px] text-ink-2">
            Every configuration saw the same twelve pages and was scored by the same
            code. Incomplete runs are shown but never compared.
          </caption>
          <thead>
            <tr className="border-y border-hairline bg-plane text-[11px] uppercase tracking-[0.05em] text-ink-2">
              <th scope="col" className="px-4 py-2.5 text-left font-semibold">Config</th>
              <th scope="col" className="px-4 py-2.5 text-left font-semibold">What it adds</th>
              <th scope="col" className="px-4 py-2.5 text-right font-semibold">Usable fix rate</th>
              <th scope="col" className="px-4 py-2.5 text-right font-semibold">Beyond scanner</th>
              <th scope="col" className="px-4 py-2.5 text-right font-semibold">Gates passed</th>
              <th scope="col" className="px-4 py-2.5 text-right font-semibold">$ / page</th>
            </tr>
          </thead>
          <tbody>
            {configs.map((config) => (
              <tr
                key={config.config}
                // Incompleteness is signalled by the chip and by the em-dashes in
                // the value cells, not by dimming. Our own scanner caught the
                // earlier `opacity-60` here: fading text below 4.5:1 is exactly
                // the defect this tool exists to find.
                className={
                  "border-b border-hairline last:border-0 " +
                  (config.incomplete ? "bg-surface-2" : "")
                }
              >
                <th scope="row" className="px-4 py-3 text-left align-top">
                  <span className="font-mono text-[12.5px] font-semibold text-ink">
                    {config.config}
                  </span>
                  {config.incomplete ? (
                    <span className="mt-1 block">
                      <IncompleteChip />
                    </span>
                  ) : null}
                </th>
                <td className="px-4 py-3 align-top text-ink-2">{config.label}</td>
                <td className="tabular px-4 py-3 text-right align-top font-semibold text-ink">
                  {config.incomplete ? "—" : pct(config.usableFixRate)}
                </td>
                <td className="tabular px-4 py-3 text-right align-top text-ink">
                  {config.beyond
                    ? `${config.beyond.repaired}/${config.beyond.total}`
                    : "—"}
                </td>
                <td className="tabular px-4 py-3 text-right align-top text-ink-2">
                  {config.incomplete ? "—" : `${config.safeCases}/${config.cases}`}
                </td>
                <td className="tabular px-4 py-3 text-right align-top text-ink-2">
                  {config.meanCost ? `$${config.meanCost.toFixed(3)}` : "—"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <section aria-labelledby="h-percase">
        <h2 id="h-percase" className="mb-3 text-[15px] font-semibold tracking-tight text-ink">
          Per page
        </h2>
        <div className="space-y-2">
          {complete.map((config) => (
            <div key={config.config} className="overflow-hidden rounded-xl border border-hairline bg-surface">
              <button
                type="button"
                aria-expanded={open === config.config}
                onClick={() => setOpen(open === config.config ? null : config.config)}
                className="flex w-full items-center gap-3 px-4 py-3 text-left hover:bg-surface-2"
              >
                <span className="font-mono text-[12.5px] font-semibold text-ink">
                  {config.config}
                </span>
                <span className="flex-1 text-[13px] text-ink-2">{config.label}</span>
                <span className="tabular text-[12.5px] text-ink-2">
                  {config.nodesBefore} → {config.nodesAfter}
                </span>
                <svg
                  viewBox="0 0 16 16"
                  width="14"
                  height="14"
                  aria-hidden="true"
                  focusable="false"
                  className={
                    "shrink-0 text-ink-2 transition-transform " +
                    (open === config.config ? "rotate-90" : "")
                  }
                >
                  <path d="M6 3.5L10.5 8 6 12.5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                </svg>
              </button>

              {open === config.config ? (
                <div className="overflow-x-auto border-t border-hairline">
                  <table className="w-full border-collapse text-[12.5px]">
                    <caption className="sr-only">
                      Per-page results for configuration {config.config}
                    </caption>
                    <thead>
                      <tr className="bg-plane text-[11px] uppercase tracking-[0.05em] text-ink-2">
                        <th scope="col" className="px-4 py-2 text-left font-semibold">Page</th>
                        <th scope="col" className="px-4 py-2 text-right font-semibold">Before</th>
                        <th scope="col" className="px-4 py-2 text-right font-semibold">After</th>
                        <th scope="col" className="px-4 py-2 text-right font-semibold">Usable</th>
                        <th scope="col" className="px-4 py-2 text-right font-semibold">Drift</th>
                        <th scope="col" className="px-4 py-2 text-left font-semibold">Verdict</th>
                      </tr>
                    </thead>
                    <tbody>
                      {config.perCase.map((row) => (
                        <tr key={row.caseId} className="border-t border-hairline">
                          <th scope="row" className="px-4 py-2 text-left font-mono font-normal text-ink">
                            {row.caseId}
                          </th>
                          <td className="tabular px-4 py-2 text-right text-ink-2">{row.before}</td>
                          <td className="tabular px-4 py-2 text-right text-ink">{row.after}</td>
                          <td className="tabular px-4 py-2 text-right text-ink">{pct(row.usable)}</td>
                          <td className="tabular px-4 py-2 text-right text-ink-2">{row.drift.toFixed(2)}%</td>
                          <td className="px-4 py-2">
                            <span className="inline-flex items-center gap-1.5">
                              <span
                                aria-hidden="true"
                                className={
                                  "h-2 w-2 rounded-full " +
                                  (row.safe
                                    ? "bg-[color:var(--good)]"
                                    : "bg-[color:var(--critical)]")
                                }
                              />
                              <span className="text-ink-2">
                                {row.safe ? "shippable" : "gate failed"}
                              </span>
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ) : null}
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
