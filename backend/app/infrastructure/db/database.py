from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "db.sqlite"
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
    """Cria o arquivo db.sqlite e as tabelas registradas em Base.metadata."""
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    with engine.begin() as connection:
        # Garante arquivo SQLite válido mesmo sem models ainda.
        connection.execute(text("PRAGMA user_version = 1"))
        Base.metadata.create_all(bind=connection)
