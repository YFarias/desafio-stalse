from contextlib import asynccontextmanager
import importlib.util
from pathlib import Path

from fastapi import FastAPI

from src.application.controllers.metrics_controller import router as metrics_router
from src.application.controllers.tickets_controller import router as tickets_router
from src.infrastructure.db.database import SessionLocal, init_db
from src.infrastructure.seeds.seed_loader import load_seed_tickets

PROJECT_ROOT = Path(__file__).resolve().parents[2]

def _ensure_metrics() -> None:
    metrics_path = PROJECT_ROOT / "data" / "processed" / "metrics.json"
    if metrics_path.exists():
        return

    etl_path = PROJECT_ROOT / "data" / "etl.py"
    spec = importlib.util.spec_from_file_location("mini_inbox_etl", etl_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load ETL script at {etl_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.run_etl()


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    db = SessionLocal()
    try:
        load_seed_tickets(db)
    finally:
        db.close()
    _ensure_metrics()
    yield


app = FastAPI(title="Mini Inbox — Desafio Stalse", lifespan=lifespan)
app.include_router(tickets_router)
app.include_router(metrics_router)


@app.get("/health")
def health():
    return {"status": "ok"}
