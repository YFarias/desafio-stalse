from src.infrastructure.repositories.ticket_repository import TicketRepository
from src.domain.entities.ticket import Ticket

class TicketRepositoryPort(TicketRepository):
    """Contrato de persistência do Ticket (domínio)."""

    def get_all_tickets(
        self,
        *,
        status: str | None = None,
        priority: str | None = None,
    ) -> list[Ticket]: ...

    def update_ticket(self, ticket: Ticket) -> Ticket | None: ...

    def create_ticket(self, ticket: Ticket) -> Ticket: ...
