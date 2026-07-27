import type { Gender, TicketPriority, TicketStatus } from "@/lib/api/types";

export type ChipTone = "default" | "success" | "warning" | "danger" | "info";

const GENDER_LABELS: Record<Gender, string> = {
  male: "Homem",
  female: "Mulher",
  other: "Outro",
};

export function formatTicketDate(value: string) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return new Intl.DateTimeFormat("pt-BR", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(date);
}

export function formatGender(gender: Gender) {
  return GENDER_LABELS[gender] ?? gender;
}

export function statusTone(status: TicketStatus): ChipTone {
  if (status === "open") return "info";
  if (status === "in_progress") return "warning";
  return "success";
}

export function priorityTone(priority: TicketPriority): ChipTone {
  if (priority === "high") return "danger";
  if (priority === "medium") return "warning";
  return "default";
}
