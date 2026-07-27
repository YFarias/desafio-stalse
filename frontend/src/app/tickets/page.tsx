import { TicketsTable } from "@/components/tickets-table";
import { getTickets } from "@/lib/api/tickets";

export default async function TicketsPage() {
  const tickets = await getTickets();

  return (
    <div className="flex w-full min-w-0 flex-col gap-2">
      <h1 className="font-heading text-base font-medium tracking-tight sm:text-lg mb-4">
        Tickets
      </h1>
      <TicketsTable tickets={tickets} />
    </div>
  );
}
