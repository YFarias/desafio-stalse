import uuid

from sqlalchemy import Column, DateTime, Integer, String, Uuid

from src.infrastructure.db.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Uuid, primary_key=True, default=uuid.uuid4, index=True)
    created_at = Column(DateTime, nullable=False)

    customer_name = Column(String, nullable=False)
    customer_channel_type = Column(String, nullable=False)
    customer_channel = Column(String, nullable=False)
    customer_age = Column(Integer, nullable=True)
    customer_gender = Column(String, nullable=True)

    subject = Column(String, nullable=False)
    status = Column(String, nullable=False)
    priority = Column(String, nullable=False)

    # Metadados do dataset/ETL
    ticket_type = Column(String, nullable=True)
    product_purchased = Column(String, nullable=True)
    description = Column(String, nullable=True)
    resolution = Column(String, nullable=True)
    first_response_time = Column(DateTime, nullable=True)
    time_to_resolution = Column(DateTime, nullable=True)
    satisfaction_rating = Column(Integer, nullable=True)

    def __repr__(self):
        return f"<Ticket {self.id}>"
