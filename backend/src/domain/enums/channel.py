import enum


class TicketChannel(enum.Enum):
    EMAIL = "email"
    CHAT = "chat"
    PHONE = "phone"
    SOCIAL_MEDIA = "social_media"

    def __str__(self) -> str:
        return self.value