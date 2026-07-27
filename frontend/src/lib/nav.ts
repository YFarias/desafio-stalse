import { LayoutDashboard, Ticket, type LucideIcon } from "lucide-react";

import { appRoutes } from "@/lib/api/routes";

export type NavItem = {
  href: string;
  label: string;
  icon: LucideIcon;
};

export const navItems: NavItem[] = [
  {
    href: appRoutes.dashboard,
    label: "Dashboard",
    icon: LayoutDashboard,
  },
  {
    href: appRoutes.tickets,
    label: "Tickets",
    icon: Ticket,
  },
];

export function isNavItemActive(pathname: string, href: string): boolean {
  if (href === appRoutes.dashboard) {
    return pathname === appRoutes.dashboard;
  }
  return pathname.startsWith(href);
}
