from pydantic import BaseModel, model_validator

from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus


class UpdateTicketRequest(BaseModel):

    status: TicketStatus | None = None
    priority: TicketPriority | None = None

    @model_validator(mode="after")
    def require_at_least_one_field(self) -> "UpdateTicketRequest":
        if self.status is None and self.priority is None:
            raise ValueError("Informe status e/ou prioridade")
        return self
