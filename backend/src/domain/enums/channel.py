import enum


class TicketChannel(enum.Enum):
    """Canais de atendimento"""

    EMAIL = "email"
    CHAT = "chat"
    PHONE = "phone"
    SOCIAL_MEDIA = "social_media"  # presente no dataset Kaggle

    def __str__(self) -> str:
        return self.value