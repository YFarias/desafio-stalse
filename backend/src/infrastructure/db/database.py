from collections.abc import Generator
from pathlib import Path
import os

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

BASE_DIR = Path(__file__).resolve().parents[3]
DATABASE_PATH = Path(os.getenv("TICKETS_DB_PATH", str(BASE_DIR / "tickets.db")))
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    import src.infrastructure.models.tickets  

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with engine.begin() as connection:
        connection.execute(text("PRAGMA user_version = 1"))
        Base.metadata.create_all(bind=connection)
