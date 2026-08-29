"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const LINKS = [
  { href: "/", label: "Workbench" },
  { href: "/workflow", label: "How it works" },
  { href: "/evidence", label: "Evidence" },
  { href: "/readme", label: "README" },
];

export function MainNav() {
  const pathname = usePathname();

  return (
    <nav aria-label="Sections">
      <ul className="flex items-center gap-1 rounded-lg border border-hairline bg-surface p-1">
        {LINKS.map((link) => {
          const active =
            link.href === "/" ? pathname === "/" : pathname.startsWith(link.href);
          return (
            <li key={link.href}>
              <Link
                href={link.href}
                // aria-current is the state a screen reader announces; the
                // background is only the visual echo of it.
                aria-current={active ? "page" : undefined}
                className={
                  active
                    ? "block rounded-md bg-accent px-3 py-1.5 text-[13.5px] font-semibold text-[color:var(--accent-ink)] no-underline"
                    : "block rounded-md px-3 py-1.5 text-[13.5px] font-medium text-ink-2 no-underline transition-colors hover:bg-surface-2 hover:text-ink"
                }
              >
                {link.label}
              </Link>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
