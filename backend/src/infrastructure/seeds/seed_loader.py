from __future__ import annotations

import json
import uuid
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm import Session

from src.domain.enums.channel import TicketChannel
from src.domain.enums.gender import Gender
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.infrastructure.models.tickets import Ticket as TicketModel

SEED_FILE = Path(__file__).resolve().parent / "tickets_seed.json"
SEED_NAMESPACE = uuid.UUID("a3f1c8e0-4b2d-4e9a-9c1f-7d6b5a4e3210")


def seed_ticket_id(seed_id: int) -> uuid.UUID:
    return uuid.uuid5(SEED_NAMESPACE, f"ticket-{seed_id}")


def _parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.fromisoformat(value)


def load_seed_tickets(db: Session) -> int:
    #Insere tickets tabela se estiver vazia
    existing = db.query(TicketModel).count()
    if existing > 0:
        return 0

    raw = json.loads(SEED_FILE.read_text(encoding="utf-8"))
    inserted = 0

    for item in raw:
        customer = item["customer"]
        ticket_type = item.get("ticket_type")
        gender = customer.get("gender")

        model = TicketModel(
            id=seed_ticket_id(int(item["id"])),
            created_at=_parse_datetime(item["created_at"]),
            customer_name=customer["name"],
            customer_channel_type=TicketChannel(customer["channel_type"]).value,
            customer_channel=customer["channel"],
            customer_age=customer.get("age"),
            customer_gender=Gender(gender).value if gender else None,
            subject=item["subject"],
            status=TicketStatus(item["status"]).value,
            priority=TicketPriority(item["priority"]).value,
            ticket_type=TicketType(ticket_type).value if ticket_type else None,
            product_purchased=item.get("product_purchased"),
            description=item.get("description"),
            resolution=item.get("resolution"),
            first_response_time=_parse_datetime(item.get("first_response_time")),
            time_to_resolution=_parse_datetime(item.get("time_to_resolution")),
            satisfaction_rating=item.get("satisfaction_rating"),
        )
        db.add(model)
        inserted += 1

    db.commit()
    return inserted
