from datetime import datetime, timezone
from uuid import uuid4

from src.application.dtos.create_ticket_requests import CreateTicketRequest
from src.domain.interface.ticket_repository_port import TicketRepositoryPort
from src.domain.entities.ticket import Ticket


class CreateTicketUseCase:
    def __init__(self, ticket_repository: TicketRepositoryPort):
        self.ticket_repository = ticket_repository

    def execute(self, request: CreateTicketRequest) -> Ticket:
        ticket = Ticket(
            id=str(uuid4()),
            subject=request.subject,
            status=request.status,
            priority=request.priority,
            ticket_type=request.ticket_type,
            customer=request.customer,
            product_purchased=request.product_purchased,
            description=request.description,
            created_at=datetime.now(timezone.utc),
            satisfaction_rating=request.satisfaction_rating,
        )
        return self.ticket_repository.create_ticket(ticket)
