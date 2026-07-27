from src.application.dtos.update_ticket_request import UpdateTicketRequest
from src.application.exceptions.ticket_exceptions import TicketNotFoundError
from src.domain.entities.ticket import Ticket
from src.domain.interface.ticket_repository_port import TicketRepositoryPort
from src.infrastructure.webhooks.n8n_client import notify_ticket_trigger


class UpdateTicketUseCase:
    def __init__(self, ticket_repository: TicketRepositoryPort):
        self.ticket_repository = ticket_repository

    def execute(self, ticket_id: str, request: UpdateTicketRequest) -> Ticket:
        ticket = self.ticket_repository.get_ticket_by_id(ticket_id)
        if ticket is None:
            raise TicketNotFoundError(ticket_id)

        status_changed = (
            request.status is not None and request.status != ticket.status
        )
        priority_changed = (
            request.priority is not None and request.priority != ticket.priority
        )

        if request.status is not None:
            ticket = ticket.change_status(request.status)
        if request.priority is not None:
            ticket = ticket.change_priority(request.priority)

        updated = self.ticket_repository.update_ticket(ticket)
        if updated is None:
            raise TicketNotFoundError(ticket_id)

        notify_ticket_trigger(
            updated,
            status_changed=status_changed,
            priority_changed=priority_changed,
        )

        return updated
