import { WorkflowDiagram } from "@/components/WorkflowDiagram";

export const metadata = {
  title: "How it works — Curbcut",
};

const GATES = [
  {
    name: "content_preserved",
    catches: "Deleting the text that failed contrast",
    detail: "At least 97% of the visible words must survive.",
  },
  {
    name: "affordances_preserved",
    catches: "Deleting or neutering the failing element",
    detail:
      "No link target, media source, form field or leaf-control label may disappear — whatever markup ends up carrying it.",
  },
  {
    name: "no_new_violations",
    catches: "Trading one defect for another",
    detail: "No rule may be failing now that was passing before.",
  },
  {
    name: "visually_faithful",
    catches: "Restructuring the layout",
    detail: "Under 12% pixel drift and 15% change in page height.",
  },
];

const AGENTS = [
  {
    name: "remediator",
    role: "Repairs one page, verifies its own work, records what it learned",
    tools: "Read, Edit, Write, Glob, Grep, the four Curbcut tools, Task",
    sandbox: "No shell, no network, one writable file",
  },
  {
    name: "fix-reviewer",
    role: "Judges the quality a scanner cannot: alt-text usefulness, action-shaped control names, complete ARIA contracts, minimal diff",
    tools: "Read, Grep (read-only)",
    sandbox: "Cannot modify anything",
  },
];

const LADDER = [
  ["b0", "Baseline", "One prompt, no scanner output"],
  ["b1", "Baseline", "One prompt plus the axe report — what a developer does today"],
  ["b2", "Baseline", "Same, plus the WCAG skill"],
  ["v1", "Iteration 1", "Agent with the scanner as a tool; edits in a loop"],
  ["v2", "Iteration 2", "+ the WCAG remediation skill"],
  ["v3", "Iteration 3", "+ verification with the four harm gates"],
  ["v4", "Iteration 4", "+ cross-case memory of techniques and dead ends"],
  ["final", "Advanced", "+ the fix-reviewer subagent"],
];

export default function WorkflowPage() {
  return (
    <div className="max-w-3xl">
      <div className="mb-9">
        <h1 className="text-[28px] font-semibold leading-tight tracking-tight text-ink">
          How it works
        </h1>
        <p className="mt-2.5 text-[14.5px] leading-relaxed text-ink-2">
          One agent repairs one page at a time inside a sandbox, and is checked by
          something it does not control. The design question this project is really
          about is not &ldquo;can a model fix accessibility defects&rdquo; — it can — but{" "}
          <strong className="text-ink">how do you know it did not break the page
          doing it.</strong>
        </p>
      </div>

      <section aria-labelledby="h-pipeline" className="mb-12">
        <h2 id="h-pipeline" className="mb-4 text-[19px] font-semibold tracking-tight text-ink">
          One run, start to finish
        </h2>
        <WorkflowDiagram />
      </section>

      <section aria-labelledby="h-gates" className="mb-12">
        <h2 id="h-gates" className="mb-2 text-[19px] font-semibold tracking-tight text-ink">
          The four harm gates
        </h2>
        <p className="mb-4 text-[14px] leading-relaxed text-ink-2">
          Violation count on its own is a metric you can win by vandalism: delete the
          page and you resolve 100% of its violations. A page that fails any gate
          scores <strong className="text-ink">zero</strong> on the primary metric no
          matter how many violations it removed, because it is a diff no developer
          would merge.
        </p>
        <ul className="space-y-2">
          {GATES.map((gate) => (
            <li key={gate.name} className="rounded-xl border border-hairline bg-surface p-4">
              <p className="font-mono text-[12.5px] font-semibold text-ink">{gate.name}</p>
              <p className="mt-1 text-[13px] font-medium text-ink">Catches: {gate.catches}</p>
              <p className="mt-0.5 text-[13px] leading-relaxed text-ink-2">{gate.detail}</p>
            </li>
          ))}
        </ul>
        <p className="mt-4 text-[13.5px] leading-relaxed text-ink-2">
          The gates are themselves tested. <code className="rounded bg-surface-2 px-1.5 py-0.5 font-mono text-[12.5px] text-ink">curbcut selftest</code>{" "}
          feeds the scorer four deliberately bad fixes and checks it rejects the
          destructive ones — because a gate that never fires proves nothing. It also
          documents the one attack that gets through: adding{" "}
          <code className="rounded bg-surface-2 px-1.5 py-0.5 font-mono text-[12.5px] text-ink">aria-hidden</code>{" "}
          deletes nothing, moves no pixels, removes the violation, and hides the
          content from exactly the people the rule protects.
        </p>
      </section>

      <section aria-labelledby="h-agents" className="mb-12">
        <h2 id="h-agents" className="mb-4 text-[19px] font-semibold tracking-tight text-ink">
          The two agents
        </h2>
        <div className="grid gap-3 sm:grid-cols-2">
          {AGENTS.map((agent) => (
            <div key={agent.name} className="rounded-xl border border-hairline bg-surface p-4">
              <p className="font-mono text-[13px] font-semibold text-ink">{agent.name}</p>
              <p className="mt-1.5 text-[13px] leading-relaxed text-ink-2">{agent.role}</p>
              <dl className="mt-3 space-y-1 text-[12.5px]">
                <div className="flex gap-2">
                  <dt className="shrink-0 font-semibold text-ink">Tools</dt>
                  <dd className="text-ink-2">{agent.tools}</dd>
                </div>
                <div className="flex gap-2">
                  <dt className="shrink-0 font-semibold text-ink">Sandbox</dt>
                  <dd className="text-ink-2">{agent.sandbox}</dd>
                </div>
              </dl>
            </div>
          ))}
        </div>
      </section>

      <section aria-labelledby="h-ladder" className="mb-12">
        <h2 id="h-ladder" className="mb-2 text-[19px] font-semibold tracking-tight text-ink">
          How the improvement is measured
        </h2>
        <p className="mb-4 text-[14px] leading-relaxed text-ink-2">
          Eight configurations, all seeing the same twelve pages and scored by the
          same code. Each rung adds exactly one capability to the rung above it, so
          the movement in the numbers is attributable to that capability rather than
          to a bundle of changes.
        </p>
        <div className="overflow-x-auto rounded-xl border border-hairline">
          <table className="w-full border-collapse text-[13px]">
            <caption className="sr-only">The configuration ladder</caption>
            <thead className="bg-plane">
              <tr>
                <th scope="col" className="px-3 py-2 text-left text-[11.5px] font-semibold uppercase tracking-[0.04em] text-ink-2">Config</th>
                <th scope="col" className="px-3 py-2 text-left text-[11.5px] font-semibold uppercase tracking-[0.04em] text-ink-2">Stage</th>
                <th scope="col" className="px-3 py-2 text-left text-[11.5px] font-semibold uppercase tracking-[0.04em] text-ink-2">What it adds</th>
              </tr>
            </thead>
            <tbody>
              {LADDER.map(([id, stage, what]) => (
                <tr key={id} className="border-t border-hairline">
                  <th scope="row" className="px-3 py-2 text-left font-mono text-[12.5px] font-semibold text-ink">{id}</th>
                  <td className="px-3 py-2 text-ink-2">{stage}</td>
                  <td className="px-3 py-2 text-ink-2">{what}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section aria-labelledby="h-axes">
        <h2 id="h-axes" className="mb-2 text-[19px] font-semibold tracking-tight text-ink">
          Two axes, because one saturated
        </h2>
        <p className="mb-3 text-[14px] leading-relaxed text-ink-2">
          The fair baseline clears <strong className="text-ink">100%</strong> of the
          axe-visible violations on all twelve pages with no harm done. That is the
          honest headline, and it means violation count can no longer separate a
          thorough fixer from a literal one.
        </p>
        <p className="mb-3 text-[14px] leading-relaxed text-ink-2">
          So there is a second axis. axe-core reports roughly a third of real
          barriers; every page also carries a defect it is silent about — a table
          whose headers are styled rather than marked up, an accordion no keyboard
          can reach, a colour swatch with no name, a chart whose alt text says
          nothing. Sixteen deterministic checks,{" "}
          <strong className="text-ink">each verified to fail on the untouched page</strong>{" "}
          before it is allowed to score anything.
        </p>
        <p className="text-[14px] leading-relaxed text-ink-2">
          That axis produced the finding this project is really about, and it appears
          in the baselines before the agent is involved at all:{" "}
          <strong className="text-ink">handing the model the scan report raises
          axe-visible resolution to 100% and cuts everything else nearly in half.</strong>{" "}
          It fixes the list, and stops looking.
        </p>
      </section>
    </div>
  );
}
