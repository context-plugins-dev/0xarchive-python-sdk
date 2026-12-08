from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format0XarchiveWebhooksEndpointsApi(str, Enum):
    """Delivery format. Omit it to detect from the URL: a Discord webhook URL becomes ``discord``, a Slack
    incoming-webhook URL becomes ``slack``, anything else ``json``. Case-insensitive. Telegram endpoints are created by
    connecting a chat, not here."""

    JSON = "json"
    DISCORD = "discord"
    SLACK = "slack"

    __str__ = str.__str__


Format0XarchiveWebhooksEndpointsApiOrStr: TypeAlias = Annotated[
    Format0XarchiveWebhooksEndpointsApi | str, open_enum_validator(Format0XarchiveWebhooksEndpointsApi)
]
