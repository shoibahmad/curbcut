import type { Metadata } from "next";
import "./globals.css";
import { ThemeToggle } from "@/components/ThemeToggle";
import { MainNav } from "@/components/MainNav";

export const metadata: Metadata = {
  title: "Curbcut — accessibility remediation with proof",
  description:
    "Repairs WCAG 2.1 A/AA defects in HTML pages and proves it did no harm doing it.",
};

/**
 * Applied before first paint so a dark-mode user never sees a white flash.
 * Kept deliberately tiny and dependency-free.
 */
const THEME_BOOTSTRAP = `
(function () {
  try {
    var saved = localStorage.getItem("curbcut-theme");
    if (saved === "dark" || saved === "light") {
      document.documentElement.setAttribute("data-theme", saved);
    }
  } catch (e) {}
})();
`;

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: THEME_BOOTSTRAP }} />
      </head>
      <body className="min-h-screen antialiased">
        <a className="skip-link" href="#main">
          Skip to main content
        </a>

        <header className="sticky top-0 z-30 border-b border-hairline bg-plane/85 backdrop-blur-sm">
          <div className="relative mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-y-3 px-5 py-3.5">
            {/* Left: Logo */}
            <div className="flex items-center">
              <a
                href="/"
                className="flex items-center gap-2.5 rounded-md text-ink no-underline"
              >
                <span
                  aria-hidden="true"
                  className="flex h-8 w-8 items-center justify-center rounded-lg bg-accent text-[color:var(--accent-ink)]"
                >
                  <svg viewBox="0 0 24 24" width="18" height="18" focusable="false">
                    <path
                      d="M3 17.5h18"
                      stroke="currentColor"
                      strokeWidth="2.2"
                      strokeLinecap="round"
                    />
                    <path
                      d="M7.5 17.5V10a4.5 4.5 0 0 1 9 0v7.5"
                      stroke="currentColor"
                      strokeWidth="2.2"
                      fill="none"
                    />
                  </svg>
                </span>
                <span className="leading-tight">
                  <span className="block text-[15px] font-semibold tracking-tight">
                    Curbcut
                  </span>
                  <span className="hidden text-[11.5px] text-ink-2 sm:block">
                    accessibility remediation, with proof
                  </span>
                </span>
              </a>
            </div>

            {/* Center: Navigation — centered on page */}
            <div className="order-3 flex w-full justify-center md:order-2 md:w-auto md:absolute md:left-1/2 md:top-1/2 md:-translate-x-1/2 md:-translate-y-1/2">
              <MainNav />
            </div>

            {/* Right: Theme toggle */}
            <div className="order-2 flex items-center md:order-3">
              <ThemeToggle />
            </div>
          </div>
        </header>

        <main id="main" tabIndex={-1} className="mx-auto max-w-6xl px-5 py-10">
          {children}
        </main>

        <footer className="mt-16 border-t border-hairline">
          <div className="mx-auto max-w-6xl space-y-1.5 px-5 py-8 text-[13px] text-ink-2">
            <p>
              Measured with axe-core 4.10.2 restricted to WCAG 2.1 levels A and AA —
              the rule set EN 301 549 and the European Accessibility Act reference.
            </p>
            <p>
              Automated checks catch a minority of real barriers. Captions, keyboard
              interaction and screen-reader behaviour still need a person.
            </p>
          </div>
        </footer>
      </body>
    </html>
  );
}
