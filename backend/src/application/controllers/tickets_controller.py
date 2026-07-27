from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from src.application.dtos.create_ticket_requests import CreateTicketRequest
from src.application.dtos.ticket_response import TicketResponse
from src.application.dtos.update_ticket_request import UpdateTicketRequest
from src.application.exceptions.ticket_exceptions import TicketNotFoundError
from src.application.use_cases.create_ticket_use_case import CreateTicketUseCase
from src.application.use_cases.get_tickets_use_case import GetTicketsUseCase
from src.application.use_cases.update_ticket_use_case import UpdateTicketUseCase
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.infrastructure.db.database import get_db
from src.infrastructure.repositories.ticket_repository import TicketRepository

router = APIRouter(prefix="/tickets", tags=["tickets"])


def get_ticket_repository(db: Session = Depends(get_db)) -> TicketRepository:
    return TicketRepository(db)


@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(
    payload: CreateTicketRequest,
    repository: TicketRepository = Depends(get_ticket_repository),
) -> TicketResponse:
    ticket = CreateTicketUseCase(repository).execute(payload)
    return TicketResponse.from_entity(ticket)


@router.get("/", response_model=list[TicketResponse])
def list_tickets(
    status_filter: TicketStatus | None = Query(default=None, alias="status"),
    priority_filter: TicketPriority | None = Query(default=None, alias="priority"),
    repository: TicketRepository = Depends(get_ticket_repository),
) -> list[TicketResponse]:
    tickets = GetTicketsUseCase(repository).execute(
        status=status_filter,
        priority=priority_filter,
    )
    return [TicketResponse.from_entity(ticket) for ticket in tickets]


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: str,
    repository: TicketRepository = Depends(get_ticket_repository),
) -> TicketResponse:
    ticket = GetTicketsUseCase(repository).execute_by_id(ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket não encontrado",
        )
    return TicketResponse.from_entity(ticket)


@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: str,
    payload: UpdateTicketRequest,
    repository: TicketRepository = Depends(get_ticket_repository),
) -> TicketResponse:
    try:
        ticket = UpdateTicketUseCase(repository).execute(ticket_id, payload)
    except TicketNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
    return TicketResponse.from_entity(ticket)
