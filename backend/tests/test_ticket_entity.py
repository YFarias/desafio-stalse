from datetime import datetime, timezone

from src.domain.entities.ticket import Ticket
from src.domain.enums.channel import TicketChannel
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.shared.customer import Customer


def _ticket() -> Ticket:
    return Ticket(
        id="11111111-1111-1111-1111-111111111111",
        subject="Teste",
        status=TicketStatus.OPEN,
        priority=TicketPriority.LOW,
        customer=Customer(
            name="Ana",
            channel_type=TicketChannel.EMAIL,
            channel="ana@email.com",
        ),
        created_at=datetime.now(timezone.utc),
    )


def test_change_status():
    ticket = _ticket().change_status(TicketStatus.CLOSED)
    assert ticket.status == TicketStatus.CLOSED
    assert ticket.priority == TicketPriority.LOW


def test_change_priority():
    ticket = _ticket().change_priority(TicketPriority.HIGH)
    assert ticket.priority == TicketPriority.HIGH
    assert ticket.status == TicketStatus.OPEN
