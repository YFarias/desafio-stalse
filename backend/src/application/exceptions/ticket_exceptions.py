class TicketNotFoundError(Exception):
    """Ticket não encontrado no domínio."""

    def __init__(self, ticket_id: str):
        self.ticket_id = ticket_id
        super().__init__(f"Ticket not found: {ticket_id}")
