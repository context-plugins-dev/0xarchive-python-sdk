from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format0XArchiveWebhooksEndpointsApi(str, Enum):
    """How deliveries are rendered. ``json``: the signed JSON envelope (``WebhookDeliveryEnvelope``). ``discord`` and
    ``slack``: a chat message in that service's webhook format, still signed. ``telegram``: a message posted to a
    connected Telegram chat; Telegram endpoints are created by connecting a chat, not by URL, and their deliveries carry
    no signature."""

    JSON = "json"
    DISCORD = "discord"
    SLACK = "slack"
    TELEGRAM = "telegram"

    __str__ = str.__str__


Format0XArchiveWebhooksEndpointsApiOrStr: TypeAlias = Annotated[
    Format0XArchiveWebhooksEndpointsApi | str, open_enum_validator(Format0XArchiveWebhooksEndpointsApi)
]
