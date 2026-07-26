from datetime import datetime

from pydantic import BaseModel, Field

from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.domain.shared.customer import Customer


class Ticket(BaseModel):

    id: str
    subject: str
    status: TicketStatus
    priority: TicketPriority
    customer: Customer
    created_at: datetime
    
    # Campos opcionais vindos do dataset/ETL 
    ticket_type: TicketType | None = None
    product_purchased: str | None = None
    description: str | None = None
    resolution: str | None = None
    first_response_time: datetime | None = None
    time_to_resolution: datetime | None = None
    satisfaction_rating: int | None = Field(default=None, ge=1, le=5)

    def change_status(self, status: TicketStatus) -> "Ticket":
        """Atendente altera o ciclo de vida do ticket."""
        return self.model_copy(update={"status": status})

    def change_priority(self, priority: TicketPriority) -> "Ticket":
        """Atendente altera a urgência do ticket."""
        return self.model_copy(update={"priority": priority})
