from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.infrastructure.db.database import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="Desafio Stalse", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}
