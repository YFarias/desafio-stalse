"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Menu } from "lucide-react";

import { BrandLogo } from "@/components/brand-logo";
import { Button } from "@/components/ui/button";
import {
  Sheet,
  SheetClose,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
  SheetTrigger,
} from "@/components/ui/sheet";
import { isNavItemActive, navItems } from "@/lib/nav";
import { cn } from "@/lib/utils";

export function NavDrawer() {
  const pathname = usePathname();

  return (
    <Sheet>
      <SheetTrigger
        render={
          <Button variant="outline" size="icon" aria-label="Abrir menu" />
        }
      >
        <Menu />
      </SheetTrigger>

      <SheetContent side="left" className="w-[min(18rem,85vw)] p-0">
        <SheetHeader className="items-center border-b border-border px-3 py-3">
          <SheetTitle className="sr-only">Stalse Analytics</SheetTitle>
          <SheetDescription className="sr-only">
            Navegação do sistema de tickets
          </SheetDescription>
          <BrandLogo size="md" />
        </SheetHeader>

        <nav className="flex flex-col gap-1 p-3" aria-label="Principal">
          {navItems.map(({ href, label, icon: Icon }) => {
            const isActive = isNavItemActive(pathname, href);

            return (
              <SheetClose
                key={href}
                render={
                  <Link
                    href={href}
                    className={cn(
                      "flex min-h-10 items-center gap-2 rounded-lg px-3 py-2 text-[14px] font-medium transition-colors",
                      isActive
                        ? "bg-sidebar-accent text-sidebar-accent-foreground"
                        : "text-muted-foreground hover:bg-muted hover:text-foreground",
                    )}
                  />
                }
              >
                <Icon className="size-4 shrink-0" />
                {label}
              </SheetClose>
            );
          })}
        </nav>
      </SheetContent>
    </Sheet>
  );
}
