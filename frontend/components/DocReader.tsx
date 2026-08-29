"use client";

import { useEffect, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { API_BASE, ApiError } from "@/lib/api";

interface DocSummary {
  id: string;
  title: string;
  blurb: string;
  available: boolean;
}

interface DocContent {
  id: string;
  title: string;
  blurb: string;
  markdown: string;
}

/**
 * Reads the project's own documentation, served from the committed files rather
 * than a copy, so what a reader sees in the app is what is in the repository.
 *
 * Markdown is rendered with explicit element overrides instead of a prose
 * plugin: this is an accessibility tool, so the headings, tables and links have
 * to be correct markup rather than styled divs.
 */
export function DocReader() {
  const [docs, setDocs] = useState<DocSummary[]>([]);
  const [active, setActive] = useState<string>("readme");
  const [content, setContent] = useState<DocContent | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API_BASE}/api/docs`)
      .then((r) => r.json())
      .then(setDocs)
      .catch(() =>
        setError(
          `Cannot reach the Curbcut API at ${API_BASE}. Start it with \`python -m curbcut serve\`.`,
        ),
      );
  }, []);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError(null);
    fetch(`${API_BASE}/api/docs/${active}`)
      .then(async (r) => {
        if (!r.ok) throw new ApiError(`Could not load that document (${r.status})`, r.status);
        return r.json();
      })
      .then((data: DocContent) => {
        if (!cancelled) setContent(data);
      })
      .catch((err) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Load failed.");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [active]);

  return (
    <div className="grid gap-6 lg:grid-cols-[220px_1fr]">
      <nav aria-label="Documents" className="lg:sticky lg:top-24 lg:self-start">
        <ul className="flex flex-wrap gap-1.5 lg:flex-col">
          {docs.map((doc) => {
            const selected = doc.id === active;
            return (
              <li key={doc.id}>
                <button
                  type="button"
                  onClick={() => setActive(doc.id)}
                  aria-current={selected ? "true" : undefined}
                  disabled={!doc.available}
                  className={
                    "w-full rounded-lg px-3 py-2 text-left text-[13px] transition-colors disabled:cursor-not-allowed disabled:opacity-50 " +
                    (selected
                      ? "bg-accent font-semibold text-[color:var(--accent-ink)]"
                      : "text-ink-2 hover:bg-surface-2 hover:text-ink")
                  }
                >
                  <span className="block font-semibold">{doc.title}</span>
                  <span
                    className={
                      "mt-0.5 block text-[11.5px] leading-snug " +
                      (selected ? "opacity-100" : "text-ink-2")
                    }
                  >
                    {doc.blurb}
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      </nav>

      <div className="min-w-0">
        {error ? (
          <p
            role="alert"
            className="rounded-lg border border-[color:var(--critical)] bg-surface px-3.5 py-2.5 text-[13px] text-ink"
          >
            {error}
          </p>
        ) : loading ? (
          <p role="status" className="text-[13.5px] text-ink-2">
            Loading…
          </p>
        ) : content ? (
          <article className="min-w-0 rounded-xl border border-hairline bg-surface px-6 py-6 sm:px-8">
            <Markdown source={content.markdown} />
          </article>
        ) : null}
      </div>
    </div>
  );
}

function Markdown({ source }: { source: string }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      components={{
        h1: (props) => (
          <h1 className="mb-3 mt-8 text-[26px] font-semibold tracking-tight text-ink first:mt-0" {...props} />
        ),
        h2: (props) => (
          <h2 className="mb-2.5 mt-9 border-t border-hairline pt-7 text-[20px] font-semibold tracking-tight text-ink first:mt-0 first:border-0 first:pt-0" {...props} />
        ),
        h3: (props) => (
          <h3 className="mb-2 mt-6 text-[15.5px] font-semibold text-ink" {...props} />
        ),
        h4: (props) => (
          <h4 className="mb-1.5 mt-5 text-[14px] font-semibold text-ink" {...props} />
        ),
        p: (props) => (
          <p className="mb-3.5 text-[14px] leading-relaxed text-ink-2" {...props} />
        ),
        a: (props) => (
          // Underlined, not colour-alone: WCAG 1.4.1, the rule this tool enforces.
          <a className="text-accent underline underline-offset-2 hover:text-accent-hover" {...props} />
        ),
        ul: (props) => (
          <ul className="mb-4 list-disc space-y-1.5 pl-5 text-[14px] leading-relaxed text-ink-2" {...props} />
        ),
        ol: (props) => (
          <ol className="mb-4 list-decimal space-y-1.5 pl-5 text-[14px] leading-relaxed text-ink-2" {...props} />
        ),
        li: (props) => <li className="pl-1" {...props} />,
        strong: (props) => <strong className="font-semibold text-ink" {...props} />,
        blockquote: (props) => (
          <blockquote className="mb-4 border-l-2 border-accent pl-4 text-[14px] italic text-ink-2" {...props} />
        ),
        hr: () => <hr className="my-8 border-0 border-t border-hairline" />,
        code: ({ className, children, ...props }) => {
          const isBlock = Boolean(className);
          if (isBlock) {
            return (
              <code className="font-mono text-[12.5px] leading-relaxed text-ink" {...props}>
                {children}
              </code>
            );
          }
          return (
            <code className="rounded bg-surface-2 px-1.5 py-0.5 font-mono text-[12.5px] text-ink" {...props}>
              {children}
            </code>
          );
        },
        pre: (props) => (
          <pre
            // A wide code block scrolls inside its own box; the page never
            // scrolls sideways.
            className="mb-4 overflow-x-auto rounded-lg border border-hairline bg-plane p-3.5"
            {...props}
          />
        ),
        table: (props) => (
          <div className="mb-5 overflow-x-auto rounded-lg border border-hairline">
            <table className="w-full border-collapse text-[13px]" {...props} />
          </div>
        ),
        thead: (props) => <thead className="bg-plane" {...props} />,
        th: (props) => (
          <th
            scope="col"
            className="border-b border-hairline px-3 py-2 text-left text-[11.5px] font-semibold uppercase tracking-[0.04em] text-ink-2"
            {...props}
          />
        ),
        td: (props) => (
          <td className="border-b border-hairline px-3 py-2 align-top text-ink-2 last:border-0" {...props} />
        ),
        img: (props) => (
          // eslint-disable-next-line @next/next/no-img-element
          <img className="my-4 max-w-full rounded-lg border border-hairline" alt={props.alt ?? ""} {...props} />
        ),
      }}
    >
      {source}
    </ReactMarkdown>
  );
}
