import { BrandLogo } from "@/components/brand-logo";
import { NavDrawer } from "@/components/ui/navDrawer";
import { Sidebar } from "@/components/ui/sidebar";

export function AppShell({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-svh min-w-0 flex-1 overflow-x-hidden bg-background">
      <Sidebar />
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="sticky top-0 z-10 flex items-center gap-2 border-b border-border bg-background/95 px-3 py-2 backdrop-blur supports-backdrop-filter:bg-background/80 md:hidden">
          <NavDrawer />
          <BrandLogo size="sm" />
        </header>
        <main className="min-w-0 flex-1 overflow-x-hidden bg-background p-3 sm:p-4 md:p-6">
          {children}
        </main>
      </div>
    </div>
  );
}
