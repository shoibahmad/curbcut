"use client";

import { useEffect, useState } from "react";

type Theme = "light" | "dark";

/**
 * The label carries the state, not just the icon, so the control is meaningful
 * to a screen reader and to anyone who cannot distinguish the two glyphs.
 */
export function ThemeToggle() {
  const [theme, setTheme] = useState<Theme | null>(null);

  useEffect(() => {
    const stored = localStorage.getItem("curbcut-theme");
    if (stored === "dark" || stored === "light") {
      setTheme(stored);
      return;
    }
    setTheme(
      window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light",
    );
  }, []);

  function toggle() {
    const next: Theme = theme === "dark" ? "light" : "dark";
    setTheme(next);
    document.documentElement.setAttribute("data-theme", next);
    try {
      localStorage.setItem("curbcut-theme", next);
    } catch {
      /* private browsing: the choice simply will not persist */
    }
  }

  // Render a stable placeholder until the client knows the real theme, so the
  // button never claims the wrong state during hydration.
  const isDark = theme === "dark";
  const label = theme === null
    ? "Switch theme"
    : isDark
      ? "Switch to light theme"
      : "Switch to dark theme";

  return (
    <button
      type="button"
      onClick={toggle}
      aria-label={label}
      title={label}
      className="flex h-9 w-9 items-center justify-center rounded-lg border border-hairline bg-surface text-ink-2 transition-colors hover:border-hairline-strong hover:text-ink"
    >
      {theme === null ? (
        <span className="h-4 w-4" aria-hidden="true" />
      ) : isDark ? (
        <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false">
          <circle cx="10" cy="10" r="3.8" fill="currentColor" />
          <path
            d="M10 1.4v2.1M10 16.5v2.1M1.4 10h2.1M16.5 10h2.1M4 4l1.5 1.5M14.5 14.5 16 16M16 4l-1.5 1.5M5.5 14.5 4 16"
            stroke="currentColor"
            strokeWidth="1.6"
            strokeLinecap="round"
          />
        </svg>
      ) : (
        <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false">
          <path
            d="M17.2 12.6A7.6 7.6 0 0 1 7.4 2.8a7.6 7.6 0 1 0 9.8 9.8z"
            fill="currentColor"
          />
        </svg>
      )}
    </button>
  );
}
