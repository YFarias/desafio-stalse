import json
from pathlib import Path

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter(prefix="/metrics", tags=["metrics"])

METRICS_PATH = (
    Path(__file__).resolve().parents[4] / "data" / "processed" / "metrics.json"
)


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


@router.get("/", response_model=MetricsResponse)
def get_metrics() -> MetricsResponse:
    """Retorna métricas prontas geradas pelo ETL (pandas + CSV Kaggle)."""
    if not METRICS_PATH.exists():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="metrics.json not found. Run: python data/etl.py",
        )

    payload = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    return MetricsResponse.model_validate(payload)
