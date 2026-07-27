from contextlib import asynccontextmanager
import importlib.util
import logging
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(level=logging.INFO)

from src.application.controllers.metrics_controller import router as metrics_router
from src.application.controllers.tickets_controller import router as tickets_router
from src.application.exceptions.handlers import register_exception_handlers
from src.infrastructure.db.database import SessionLocal, init_db
from src.infrastructure.seeds.seed_loader import load_seed_tickets

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _ensure_metrics() -> None:
    metrics_path = PROJECT_ROOT / "data" / "processed" / "metrics.json"
    if metrics_path.exists():
        return

    etl_path = PROJECT_ROOT / "data" / "etl.py"
    spec = importlib.util.spec_from_file_location("stalse_etl", etl_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Não foi possível carregar o ETL em {etl_path}")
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


app = FastAPI(
    title="Desafio Stalse - Mini Inbox",
    description=(
        "API: gestão de tickets e métricas"
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tickets_router)
app.include_router(metrics_router)
register_exception_handlers(app)


@app.get("/health")
def health():
    return {"status": "ok"}
