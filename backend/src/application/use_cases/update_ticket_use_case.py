from src.application.dtos.update_ticket_request import UpdateTicketRequest
from src.application.exceptions.ticket_exceptions import TicketNotFoundError
from src.domain.interface.ticket_repository_port import TicketRepositoryPort
from src.domain.entities.ticket import Ticket


class UpdateTicketUseCase:
    """Atualiza apenas status e priority — edição manual do atendente."""

    def __init__(self, ticket_repository: TicketRepositoryPort):
        self.ticket_repository = ticket_repository

    def execute(self, ticket_id: str, request: UpdateTicketRequest) -> Ticket:
        ticket = self.ticket_repository.get_ticket_by_id(ticket_id)
        if ticket is None:
            raise TicketNotFoundError(ticket_id)

        if request.status is not None:
            ticket = ticket.change_status(request.status)
        if request.priority is not None:
            ticket = ticket.change_priority(request.priority)

        updated = self.ticket_repository.update_ticket(ticket)
        if updated is None:
            raise TicketNotFoundError(ticket_id)
        return updated
