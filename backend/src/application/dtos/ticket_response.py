from datetime import datetime

from pydantic import BaseModel

from src.domain.entities.ticket import Ticket
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.domain.shared.customer import Customer


class TicketResponse(BaseModel):
    """DTO de saída da API de tickets."""

    id: str
    subject: str
    status: TicketStatus
    priority: TicketPriority
    customer: Customer
    created_at: datetime
    ticket_type: TicketType | None = None
    product_purchased: str | None = None
    description: str | None = None

    @classmethod
    def from_entity(cls, ticket: Ticket) -> "TicketResponse":
        return cls.model_validate(ticket.model_dump())
