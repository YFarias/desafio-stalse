from fastapi import APIRouter, HTTPException, status

from src.application.dtos.metrics_response import MetricsResponse
from src.application.exceptions.metrics_exceptions import MetricsNotFoundError
from src.application.use_cases.get_metrics_use_case import GetMetricsUseCase

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/", response_model=MetricsResponse)
def get_metrics() -> MetricsResponse:
    try:
        return GetMetricsUseCase().execute()
    except MetricsNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
