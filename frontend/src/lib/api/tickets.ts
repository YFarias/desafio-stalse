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

export function getTicket(id: string): Promise<Ticket> {
  return apiClient<Ticket>(apiRoutes.tickets.detail(id));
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
