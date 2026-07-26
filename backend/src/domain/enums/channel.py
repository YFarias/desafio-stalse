import enum


class TicketChannel(enum.Enum):
    """Canais de atendimento"""

    EMAIL = "email"
    CHAT = "chat"
    PHONE = "phone"
    SOCIAL_MEDIA = "social_media"  # presente no dataset Kaggle
