from __future__ import annotations

import logging
import os
from datetime import datetime, timezone

import httpx

from src.domain.entities.ticket import Ticket
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus

logger = logging.getLogger(__name__)

DEFAULT_WEBHOOK_URL = "http://localhost:5678/webhook/trigger-ticker-status"


def notify_ticket_trigger(
    ticket: Ticket,
    *,
    status_changed: bool,
    priority_changed: bool,
) -> None:
    event: str | None = None
    if status_changed and ticket.status == TicketStatus.CLOSED:
        event = "ticket_closed"
    elif priority_changed and ticket.priority == TicketPriority.HIGH:
        event = "ticket_high_priority"

    if event is None:
        return

    url = os.getenv("N8N_WEBHOOK_URL", DEFAULT_WEBHOOK_URL).strip()
    payload = {
        "event": event,
        "ticket_id": ticket.id,
        "customer_name": ticket.customer.name,
        "status": ticket.status.value,
        "priority": ticket.priority.value,
        "triggered_at": datetime.now(timezone.utc)
        .isoformat()
        .replace("+00:00", "Z"),
    }

    try:
        response = httpx.post(url, json=payload, timeout=5.0)
        response.raise_for_status()
        logger.info("Webhook n8n enviado: %s ticket_id=%s", event, ticket.id)
    except httpx.HTTPError as exc:
        logger.warning("Falha ao notificar n8n (%s): %s", url, exc)
