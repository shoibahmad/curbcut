import { Evidence } from "@/components/Evidence";

export const metadata = {
  title: "Evidence — Curbcut",
};

export default function EvidencePage() {
  return (
    <div>
      <div className="mb-8 max-w-2xl">
        <h1 className="text-[28px] font-semibold leading-tight tracking-tight text-ink">
          Evaluation evidence
        </h1>
        <p className="mt-2.5 text-[14.5px] leading-relaxed text-ink-2">
          Every configuration below saw the same twelve pages and was scored by the
          same code. A run stopped early by a provider usage limit is marked
          incomplete and excluded from comparison rather than averaged over the gap.
        </p>
      </div>
      <Evidence />
    </div>
  );
}
