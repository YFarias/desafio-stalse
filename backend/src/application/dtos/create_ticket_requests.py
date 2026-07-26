from pydantic import BaseModel, Field

from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.domain.shared.customer import Customer


class CreateTicketRequest(BaseModel):
    subject: str
    priority: TicketPriority
    customer: Customer
    status: TicketStatus = TicketStatus.OPEN
    ticket_type: TicketType | None = None
    product_purchased: str | None = None
    description: str | None = None
    satisfaction_rating: int | None = Field(default=None, ge=1, le=5)
