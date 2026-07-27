"use client";

import { useEffect, useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import { ChevronLeft, ChevronRight, Search } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Chip } from "@/components/ui/chips";
import { Input } from "@/components/ui/input";
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";
import { appRoutes } from "@/lib/api/routes";
import type { Ticket } from "@/lib/api/types";
import {
  formatTicketDate,
  priorityTone,
  statusTone,
} from "@/lib/ticket-display";

const PAGE_SIZE = 16;

type TicketsTableProps = {
  tickets: Ticket[];
};

function matchesSearch(ticket: Ticket, query: string) {
  const q = query.trim().toLowerCase();
  if (!q) return true;

  const haystack = [
    ticket.subject,
    ticket.status,
    ticket.priority,
    ticket.customer.name,
    ticket.customer.channel,
    ticket.customer.channel_type,
    formatTicketDate(ticket.created_at),
  ]
    .join(" ")
    .toLowerCase();

  return haystack.includes(q);
}

export function TicketsTable({ tickets }: TicketsTableProps) {
  const router = useRouter();
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(1);

  const filtered = useMemo(
    () => tickets.filter((ticket) => matchesSearch(ticket, search)),
    [tickets, search],
  );

  const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));

  useEffect(() => {
    setPage(1);
  }, [search]);

  useEffect(() => {
    if (page > totalPages) setPage(totalPages);
  }, [page, totalPages]);

  const pageItems = useMemo(() => {
    const start = (page - 1) * PAGE_SIZE;
    return filtered.slice(start, start + PAGE_SIZE);
  }, [filtered, page]);

  function openTicket(ticketId: string) {
    router.push(appRoutes.ticketDetail(ticketId));
  }

  return (
    <div className="flex w-full min-w-0 flex-col gap-2">
      <div className="flex w-full justify-end">
        <div className="relative w-full max-w-sm">
          <Search className="pointer-events-none absolute top-1/2 left-2.5 size-4 -translate-y-1/2 text-muted-foreground" />
          <Input
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Buscar tickets..."
            className="bg-white pl-8"
            aria-label="Buscar tickets"
          />
        </div>
      </div>

      <div className="h-[640px] overflow-auto rounded-xl bg-card ring-1 ring-foreground/10">
        <Table containerClassName="overflow-visible">
          <TableHeader className="sticky top-0 z-10 bg-card shadow-[0_1px_0_0_var(--border)]">
            <TableRow>
              <TableHead className="px-3 whitespace-nowrap">Criado em</TableHead>
              <TableHead className="px-3 whitespace-nowrap">Cliente</TableHead>
              <TableHead className="px-3 whitespace-nowrap">Canal</TableHead>
              <TableHead className="px-3 whitespace-nowrap">Assunto</TableHead>
              <TableHead className="px-3 whitespace-nowrap">Status</TableHead>
              <TableHead className="px-3 whitespace-nowrap">Prioridade</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {pageItems.length === 0 ? (
              <TableRow>
                <TableCell
                  colSpan={6}
                  className="px-3 py-8 text-center text-sm text-muted-foreground"
                >
                  Nenhum ticket encontrado.
                </TableCell>
              </TableRow>
            ) : (
              pageItems.map((ticket) => (
                <TableRow
                  key={ticket.id}
                  role="link"
                  tabIndex={0}
                  onClick={() => openTicket(ticket.id)}
                  onKeyDown={(event) => {
                    if (event.key === "Enter" || event.key === " ") {
                      event.preventDefault();
                      openTicket(ticket.id);
                    }
                  }}
                  className="cursor-pointer"
                >
                  <TableCell className="px-3 text-xs whitespace-nowrap text-muted-foreground">
                    {formatTicketDate(ticket.created_at)}
                  </TableCell>
                  <TableCell className="px-3 text-sm font-medium whitespace-nowrap">
                    {ticket.customer.name}
                  </TableCell>
                  <TableCell className="px-3 text-sm capitalize whitespace-nowrap">
                    {ticket.customer.channel_type.replaceAll("_", " ")}
                  </TableCell>
                  <TableCell className="max-w-[16rem] truncate px-3 text-sm">
                    {ticket.subject}
                  </TableCell>
                  <TableCell className="px-3">
                    <Chip tone={statusTone(ticket.status)} className="capitalize">
                      {ticket.status.replaceAll("_", " ")}
                    </Chip>
                  </TableCell>
                  <TableCell className="px-3">
                    <Chip
                      tone={priorityTone(ticket.priority)}
                      className="capitalize"
                    >
                      {ticket.priority}
                    </Chip>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </div>

      <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-border bg-card px-3 py-2">
        <p className="text-xs text-muted-foreground">
          Página {page} de {totalPages}
        </p>
        <div className="flex items-center gap-1">
          <Button
            type="button"
            variant="outline"
            size="icon-sm"
            aria-label="Página anterior"
            disabled={page <= 1}
            onClick={() => setPage((current) => Math.max(1, current - 1))}
          >
            <ChevronLeft />
          </Button>
          <Button
            type="button"
            variant="outline"
            size="icon-sm"
            aria-label="Próxima página"
            disabled={page >= totalPages}
            onClick={() =>
              setPage((current) => Math.min(totalPages, current + 1))
            }
          >
            <ChevronRight />
          </Button>
        </div>
      </div>
    </div>
  );
}
