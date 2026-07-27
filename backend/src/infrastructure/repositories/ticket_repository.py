import uuid
from typing import List

from sqlalchemy.orm import Session

from src.application.exceptions.ticket_exceptions import InvalidTicketIdError
from src.domain.entities.ticket import Ticket as TicketEntity
from src.domain.enums.channel import TicketChannel
from src.domain.enums.gender import Gender
from src.domain.enums.priority import TicketPriority
from src.domain.enums.status import TicketStatus
from src.domain.enums.ticket_type import TicketType
from src.domain.shared.customer import Customer
from src.infrastructure.models.tickets import Ticket as TicketModel


class TicketRepository:

    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _parse_ticket_id(ticket_id: str) -> uuid.UUID:
        try:
            return uuid.UUID(ticket_id)
        except ValueError as exc:
            raise InvalidTicketIdError(ticket_id) from exc

    def create_ticket(self, ticket: TicketEntity) -> TicketEntity:
        ticket_model = self._to_model(ticket)
        self.db.add(ticket_model)
        self.db.commit()
        self.db.refresh(ticket_model)
        return self._to_entity(ticket_model)

    def get_ticket_by_id(self, ticket_id: str) -> TicketEntity | None:
        ticket_uuid = self._parse_ticket_id(ticket_id)
        ticket_model = (
            self.db.query(TicketModel)
            .filter(TicketModel.id == ticket_uuid)
            .first()
        )
        if ticket_model is None:
            return None
        return self._to_entity(ticket_model)

    def get_all_tickets(
        self,
        *,
        status: str | None = None,
        priority: str | None = None,
    ) -> List[TicketEntity]:
        query = self.db.query(TicketModel)
        if status is not None:
            query = query.filter(TicketModel.status == status)
        if priority is not None:
            query = query.filter(TicketModel.priority == priority)
        return [self._to_entity(ticket_model) for ticket_model in query.all()]

    def update_ticket(self, ticket: TicketEntity) -> TicketEntity | None:
        ticket_uuid = self._parse_ticket_id(ticket.id)
        ticket_model = (
            self.db.query(TicketModel)
            .filter(TicketModel.id == ticket_uuid)
            .first()
        )
        if ticket_model is None:
            return None

        ticket_model.status = ticket.status.value
        ticket_model.priority = ticket.priority.value

        self.db.commit()
        self.db.refresh(ticket_model)
        return self._to_entity(ticket_model)

    def _to_model(self, ticket: TicketEntity) -> TicketModel:
        return TicketModel(
            id=uuid.UUID(ticket.id) if isinstance(ticket.id, str) else ticket.id,
            created_at=ticket.created_at,
            customer_name=ticket.customer.name,
            customer_channel_type=ticket.customer.channel_type.value,
            customer_channel=ticket.customer.channel,
            customer_age=ticket.customer.age,
            customer_gender=(
                ticket.customer.gender.value if ticket.customer.gender else None
            ),
            subject=ticket.subject,
            status=ticket.status.value,
            priority=ticket.priority.value,
            ticket_type=ticket.ticket_type.value if ticket.ticket_type else None,
            product_purchased=ticket.product_purchased,
            description=ticket.description,
            resolution=ticket.resolution,
            first_response_time=ticket.first_response_time,
            time_to_resolution=ticket.time_to_resolution,
            satisfaction_rating=ticket.satisfaction_rating,
        )

    def _to_entity(self, model: TicketModel) -> TicketEntity:
        return TicketEntity(
            id=str(model.id),
            subject=model.subject,
            status=TicketStatus(model.status),
            priority=TicketPriority(model.priority),
            ticket_type=TicketType(model.ticket_type) if model.ticket_type else None,
            customer=Customer(
                name=model.customer_name,
                channel_type=TicketChannel(model.customer_channel_type),
                channel=model.customer_channel,
                age=model.customer_age,
                gender=Gender(model.customer_gender) if model.customer_gender else None,
            ),
            product_purchased=model.product_purchased,
            description=model.description,
            created_at=model.created_at,
            resolution=model.resolution,
            first_response_time=model.first_response_time,
            time_to_resolution=model.time_to_resolution,
            satisfaction_rating=model.satisfaction_rating,
        )
