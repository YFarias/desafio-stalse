from pydantic import BaseModel, Field, field_validator

from src.domain.enums.channel import TicketChannel
from src.domain.enums.gender import Gender


class Customer(BaseModel):
    name: str = Field(min_length=1)
    channel_type: TicketChannel
    channel: str = Field(min_length=1)
    age: int | None = Field(default=None, ge=0)
    gender: Gender | None = None

    @field_validator("name", "channel")
    @classmethod
    def not_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("campo não pode ser vazio")
        return cleaned
