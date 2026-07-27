from pydantic import BaseModel, Field, field_validator

from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.domain.shared.customer import Customer

class CreateTicketRequest(BaseModel):
    subject: str = Field(min_length=1)
    priority: TicketPriority
    customer: Customer
    status: TicketStatus = TicketStatus.OPEN
    ticket_type: TicketType | None = None
    product_purchased: str | None = None
    description: str | None = None
    satisfaction_rating: int | None = Field(default=None, ge=1, le=5)

    @field_validator("subject")
    @classmethod
    def subject_not_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("subject não pode ser vazio")
        return cleaned
