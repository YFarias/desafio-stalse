from fastapi import APIRouter

from src.application.dtos.metrics_response import MetricsResponse
from src.application.use_cases.get_metrics_use_case import GetMetricsUseCase

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/", response_model=MetricsResponse)
def get_metrics() -> MetricsResponse:
    return GetMetricsUseCase().execute()
