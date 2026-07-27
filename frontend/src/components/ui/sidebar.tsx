"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { BrandLogo } from "@/components/brand-logo";
import { isNavItemActive, navItems } from "@/lib/nav";
import { cn } from "@/lib/utils";

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside
      className={cn(
        "sticky top-0 hidden h-svh w-60 shrink-0 flex-col text-[14px]",
        "border-r border-sidebar-border bg-sidebar text-sidebar-foreground",
        "md:flex",
      )}
    >
      <div className="flex items-center justify-center border-b border-sidebar-border bg-sidebar px-4 py-4">
        <BrandLogo priority size="lg" />
      </div>

      <nav
        className="flex flex-1 flex-col gap-1 bg-sidebar p-3"
        aria-label="Principal"
      >
        {navItems.map(({ href, label, icon: Icon }) => {
          const isActive = isNavItemActive(pathname, href);

          return (
            <Link
              key={href}
              href={href}
              className={cn(
                "flex items-center gap-2 rounded-lg px-3 py-2 text-[14px] font-medium transition-colors",
                isActive
                  ? "bg-sidebar-accent text-sidebar-accent-foreground"
                  : "text-muted-foreground hover:bg-sidebar-accent/70 hover:text-sidebar-foreground",
              )}
            >
              <Icon className="size-4" />
              {label}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
