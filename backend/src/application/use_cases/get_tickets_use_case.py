from src.domain.interface.ticket_repository_port import TicketRepositoryPort
from src.domain.entities.ticket import Ticket
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus


class GetTicketsUseCase:
    def __init__(self, ticket_repository: TicketRepositoryPort):
        self.ticket_repository = ticket_repository

    def execute(
        self,
        *,
        status: TicketStatus | None = None,
        priority: TicketPriority | None = None,
    ) -> list[Ticket]:
        return self.ticket_repository.get_all_tickets(
            status=status.value if status else None,
            priority=priority.value if priority else None,
        )

    def execute_by_id(self, ticket_id: str) -> Ticket | None:
        return self.ticket_repository.get_ticket_by_id(ticket_id)
