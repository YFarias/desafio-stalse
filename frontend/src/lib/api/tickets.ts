import { apiClient } from "./client";
import { apiRoutes } from "./routes";
import type { Ticket, TicketListFilters, UpdateTicketPayload } from "./types";

export function getTickets(filters: TicketListFilters = {}): Promise<Ticket[]> {
  return apiClient<Ticket[]>(apiRoutes.tickets.list, {
    query: {
      status: filters.status,
      priority: filters.priority,
    },
  });
}

export async function getTicketFromList(id: string): Promise<Ticket | null> {
  const tickets = await getTickets();
  return tickets.find((ticket) => ticket.id === id) ?? null;
}

export function updateTicket(
  id: string,
  payload: UpdateTicketPayload,
): Promise<Ticket> {
  return apiClient<Ticket>(apiRoutes.tickets.update(id), {
    method: "PATCH",
    body: payload,
  });
}
