from typing import Protocol

from src.domain.entities.ticket import Ticket


class TicketRepositoryPort(Protocol):
    """Contrato de persistência do Ticket (domínio). Sem dependência da infra."""

    def get_all_tickets(
        self,
        *,
        status: str | None = None,
        priority: str | None = None,
    ) -> list[Ticket]: ...

    def get_ticket_by_id(self, ticket_id: str) -> Ticket | None: ...

    def update_ticket(self, ticket: Ticket) -> Ticket | None: ...

    def create_ticket(self, ticket: Ticket) -> Ticket: ...
