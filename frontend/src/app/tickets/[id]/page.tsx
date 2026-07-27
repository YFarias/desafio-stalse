import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft } from "lucide-react";

import { TicketDetailView } from "@/components/ticket-detail-view";
import { appRoutes } from "@/lib/api/routes";
import { getTicketFromList } from "@/lib/api/tickets";

type TicketDetailPageProps = {
  params: Promise<{ id: string }>;
};

export default async function TicketDetailPage({ params }: TicketDetailPageProps) {
  const { id } = await params;
  const ticket = await getTicketFromList(id);

  if (ticket == null) {
    notFound();
  }

  return (
    <div className="mx-auto flex w-full max-w-2xl min-w-0 flex-col gap-4">
      <Link
        href={appRoutes.tickets}
        className="inline-flex w-fit items-center gap-1.5 text-sm text-muted-foreground transition-colors hover:text-foreground"
      >
        <ArrowLeft className="size-4" />
        Voltar para tickets
      </Link>

      <h1 className="font-heading text-base font-medium tracking-tight sm:text-lg">
        Detalhe do ticket
      </h1>

      <div className="rounded-xl border border-border bg-card p-4 sm:p-6">
        <TicketDetailView initialTicket={ticket} />
      </div>
    </div>
  );
}
