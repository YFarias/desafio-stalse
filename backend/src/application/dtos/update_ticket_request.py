from pydantic import BaseModel

from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus


class UpdateTicketRequest(BaseModel):
    """Campos editáveis manualmente pelo atendente."""

    status: TicketStatus | None = None
    priority: TicketPriority | None = None
