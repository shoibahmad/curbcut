import { DocReader } from "@/components/DocReader";

export const metadata = {
  title: "Documentation — Curbcut",
};

export default function ReadmePage() {
  return (
    <div>
      <div className="mb-8 max-w-2xl">
        <h1 className="text-[28px] font-semibold leading-tight tracking-tight text-ink">
          Documentation
        </h1>
        <p className="mt-2.5 text-[14.5px] leading-relaxed text-ink-2">
          The project&rsquo;s own files, served from the repository rather than a copy —
          so what you read here is exactly what is committed. The README covers the
          user and their bottleneck, the design choices, the measured results and
          the improvement changelog.
        </p>
      </div>
      <DocReader />
    </div>
  );
}
