from pathlib import Path


class MetricsNotFoundError(Exception):
    def __init__(self, metrics_path: Path):
        self.metrics_path = metrics_path
        super().__init__(
            f"Arquivo de métricas não encontrado em {metrics_path}. "
            "Execute: python data/etl.py"
        )
