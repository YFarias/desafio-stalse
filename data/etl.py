from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent
CSV_PATH = DATA_DIR / "raw" / "customer_support_tickets.csv"
PROCESSED_DIR = DATA_DIR / "processed"
METRICS_PATH = PROCESSED_DIR / "metrics.json"

# Função para carregar o DataFrame
def load_tickets_frame(path: Path = CSV_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)

    df["Date of Purchase"] = pd.to_datetime(df["Date of Purchase"], errors="coerce")
    df["First Response Time"] = pd.to_datetime(df["First Response Time"], errors="coerce")
    df["Time to Resolution"] = pd.to_datetime(df["Time to Resolution"], errors="coerce")

    return df

# Função auxiliar para converter Series em dicionário de contagens
def _value_counts_dict(series: pd.Series) -> dict[str, int]:
    return {str(k): int(v) for k, v in series.value_counts().items()}

# Função auxiliar para obter os n mais frequentes
def _top_n(series: pd.Series, n: int = 10) -> list[dict]:
    counts = series.value_counts().head(n)
    return [{"name": str(name), "count": int(count)} for name, count in counts.items()]

# Função principal para construir as métricas
def build_metrics(df: pd.DataFrame) -> dict:
    by_status = _value_counts_dict(df["Ticket Status"])
    by_priority = _value_counts_dict(df["Ticket Priority"])
    by_channel = _value_counts_dict(df["Ticket Channel"])

    purchase_day = df["Date of Purchase"].dt.date
    tickets_per_day = {
        str(day): int(count)
        for day, count in purchase_day.value_counts().sort_index().items()
        if pd.notna(day)
    }

    ratings = df["Customer Satisfaction Rating"].dropna()
    avg_satisfaction = float(ratings.mean()) if not ratings.empty else None

    return {
        "source": CSV_PATH.name,
        "total_tickets": int(len(df)),
        "tickets_per_day": tickets_per_day,
        "top_ticket_types": _top_n(df["Ticket Type"]),
        "top_subjects": _top_n(df["Ticket Subject"]),
        "top_products": _top_n(df["Product Purchased"]),
        "by_status": by_status,
        "by_priority": by_priority,
        "by_channel": by_channel,
        "avg_satisfaction": (
            round(avg_satisfaction, 2) if avg_satisfaction is not None else None
        ),
        "open_tickets": int(by_status.get("Open", 0)),
        "pending_tickets": int(by_status.get("Pending Customer Response", 0)),
        "closed_tickets": int(by_status.get("Closed", 0)),
    }

# Função principal para executar o ETL
def run_etl() -> Path:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV não encontrado: {CSV_PATH}")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = load_tickets_frame()
    metrics = build_metrics(df)
    METRICS_PATH.write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return METRICS_PATH


if __name__ == "__main__":
    path = run_etl()
    print(f"Metrics written to {path}")
