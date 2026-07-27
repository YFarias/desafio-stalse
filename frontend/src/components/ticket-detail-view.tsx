"use client";

import { useState } from "react";

import { TicketsDetails } from "@/components/tickets-details";
import type { Ticket } from "@/lib/api/types";

type TicketDetailViewProps = {
  initialTicket: Ticket;
};

export function TicketDetailView({ initialTicket }: TicketDetailViewProps) {
  const [ticket, setTicket] = useState(initialTicket);

  return (
    <TicketsDetails ticket={ticket} onTicketUpdated={setTicket} />
  );
}
