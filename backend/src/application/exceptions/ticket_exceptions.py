class TicketNotFoundError(Exception):

    def __init__(self, ticket_id: str):
        self.ticket_id = ticket_id
        super().__init__(f"Ticket não encontrado: {ticket_id}")


class InvalidTicketIdError(Exception):

    def __init__(self, ticket_id: str):
        self.ticket_id = ticket_id
        super().__init__(f"ID de ticket inválido: {ticket_id}")
