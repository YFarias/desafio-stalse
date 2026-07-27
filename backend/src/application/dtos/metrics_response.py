from pydantic import BaseModel, Field


class TopItem(BaseModel):
    name: str
    count: int


class MetricsResponse(BaseModel):
    source: str | None = None
    total_tickets: int
    tickets_per_day: dict[str, int] = Field(default_factory=dict)
    top_ticket_types: list[TopItem] = Field(default_factory=list)
    top_subjects: list[TopItem] = Field(default_factory=list)
    top_products: list[TopItem] = Field(default_factory=list)
    by_status: dict[str, int] = Field(default_factory=dict)
    by_priority: dict[str, int] = Field(default_factory=dict)
    by_channel: dict[str, int] = Field(default_factory=dict)
    avg_satisfaction: float | None = None
    open_tickets: int = 0
    pending_tickets: int = 0
    closed_tickets: int = 0
