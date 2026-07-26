from pydantic import BaseModel, Field

from src.domain.enums.channel import TicketChannel
from src.domain.enums.gender import Gender


class Customer(BaseModel):
    """Cliente que abriu a solicitação"""

    name: str
    channel_type: TicketChannel
    channel: str
    age: int | None = Field(default=None, ge=0)
    gender: Gender | None = None
