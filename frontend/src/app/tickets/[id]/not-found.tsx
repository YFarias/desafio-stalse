import Link from "next/link";

import { appRoutes } from "@/lib/api/routes";

export default function TicketNotFound() {
  return (
    <div className="mx-auto flex w-full max-w-lg flex-col gap-3 py-10 text-center">
      <h1 className="font-heading text-lg font-medium">Ticket não encontrado</h1>
      <p className="text-sm text-muted-foreground">
        O ticket solicitado não existe ou o ID é inválido.
      </p>
      <Link
        href={appRoutes.tickets}
        className="text-sm font-medium text-foreground underline-offset-4 hover:underline"
      >
        Voltar para a lista
      </Link>
    </div>
  );
}
