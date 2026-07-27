import json
from pathlib import Path

from src.application.dtos.metrics_response import MetricsResponse
from src.application.exceptions.metrics_exceptions import MetricsNotFoundError

DEFAULT_METRICS_PATH = (
    Path(__file__).resolve().parents[4] / "data" / "processed" / "metrics.json"
)


class GetMetricsUseCase:
    def __init__(self, metrics_path: Path | None = None) -> None:
        self.metrics_path = metrics_path or DEFAULT_METRICS_PATH

    def execute(self) -> MetricsResponse:
        if not self.metrics_path.exists():
            raise MetricsNotFoundError(self.metrics_path)

        payload = json.loads(self.metrics_path.read_text(encoding="utf-8"))
        return MetricsResponse.model_validate(payload)
