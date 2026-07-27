export type TicketStatus = "open" | "in_progress" | "closed";
export type TicketPriority = "low" | "medium" | "high";
export type TicketChannel = "email" | "chat" | "phone" | "social_media";
export type TicketType =
  | "technical_issue"
  | "billing_inquiry"
  | "cancellation_request"
  | "product_inquiry"
  | "refund_request";
export type Gender = "male" | "female" | "other";

export type Customer = {
  name: string;
  channel_type: TicketChannel;
  channel: string;
  age?: number | null;
  gender?: Gender | null;
};

export type Ticket = {
  id: string;
  subject: string;
  status: TicketStatus;
  priority: TicketPriority;
  customer: Customer;
  created_at: string;
  ticket_type?: TicketType | null;
  product_purchased?: string | null;
  description?: string | null;
};

export type UpdateTicketPayload = {
  status?: TicketStatus;
  priority?: TicketPriority;
};

export type TicketListFilters = {
  status?: TicketStatus;
  priority?: TicketPriority;
};

export type TopItem = {
  name: string;
  count: number;
};

export type Metrics = {
  source?: string | null;
  total_tickets: number;
  tickets_per_day: Record<string, number>;
  top_ticket_types: TopItem[];
  top_subjects: TopItem[];
  top_products: TopItem[];
  by_status: Record<string, number>;
  by_priority: Record<string, number>;
  by_channel: Record<string, number>;
  avg_satisfaction?: number | null;
  open_tickets: number;
  pending_tickets: number;
  closed_tickets: number;
};
