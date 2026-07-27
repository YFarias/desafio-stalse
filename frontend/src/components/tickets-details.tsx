"use client";

import { useState, type ReactNode } from "react";
import { Pencil } from "lucide-react";

import { EditTicketDialog } from "@/components/edit-ticket-dialog";
import { Button } from "@/components/ui/button";
import { Chip } from "@/components/ui/chips";
import type { Ticket } from "@/lib/api/types";
import {
  formatTicketDate,
  priorityTone,
  statusTone,
} from "@/lib/ticket-display";

function DetailRow({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="flex flex-col gap-0.5 border-b border-border py-2 last:border-b-0">
      <span className="text-[11px] font-medium text-muted-foreground">{label}</span>
      <div className="text-sm text-foreground">{children}</div>
    </div>
  );
}

type TicketsDetailsProps = {
  ticket: Ticket;
  onTicketUpdated?: (ticket: Ticket) => void;
};

export function TicketsDetails({ ticket, onTicketUpdated }: TicketsDetailsProps) {
  const [editOpen, setEditOpen] = useState(false);

  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-start justify-between gap-2">
        <div className="flex min-w-0 flex-col gap-1">
          <h2 className="font-heading text-base font-medium tracking-tight">
            {ticket.subject}
          </h2>
          <p className="text-xs text-muted-foreground">ID: {ticket.id}</p>
        </div>
        <Button
          type="button"
          variant="outline"
          size="icon-sm"
          aria-label="Editar ticket"
          onClick={() => setEditOpen(true)}
        >
          <Pencil />
        </Button>
      </div>

      <div className="flex flex-wrap gap-2">
        <Chip tone={statusTone(ticket.status)} className="capitalize">
          {ticket.status.replaceAll("_", " ")}
        </Chip>
        <Chip tone={priorityTone(ticket.priority)} className="capitalize">
          {ticket.priority}
        </Chip>
      </div>

      <div className="flex flex-col">
        <DetailRow label="Criado em">
          {formatTicketDate(ticket.created_at)}
        </DetailRow>
        <DetailRow label="Cliente">{ticket.customer.name}</DetailRow>
        <DetailRow label="Canal">
          <span className="capitalize">
            {ticket.customer.channel_type.replaceAll("_", " ")}
          </span>
          {ticket.customer.channel ? (
            <span className="text-muted-foreground"> · {ticket.customer.channel}</span>
          ) : null}
        </DetailRow>
        {ticket.ticket_type ? (
          <DetailRow label="Tipo">
            <span className="capitalize">
              {ticket.ticket_type.replaceAll("_", " ")}
            </span>
          </DetailRow>
        ) : null}
        {ticket.product_purchased ? (
          <DetailRow label="Produto">{ticket.product_purchased}</DetailRow>
        ) : null}
        {ticket.customer.age != null ? (
          <DetailRow label="Idade">{ticket.customer.age}</DetailRow>
        ) : null}
        {ticket.customer.gender ? (
          <DetailRow label="Gênero">
            <span className="capitalize">{ticket.customer.gender}</span>
          </DetailRow>
        ) : null}
        {ticket.description ? (
          <DetailRow label="Descrição">
            <p className="whitespace-pre-wrap text-sm leading-relaxed">
              {ticket.description}
            </p>
          </DetailRow>
        ) : null}
      </div>

      <EditTicketDialog
        ticket={ticket}
        open={editOpen}
        onOpenChange={setEditOpen}
        onSaved={(updated) => onTicketUpdated?.(updated)}
      />
    </div>
  );
}
