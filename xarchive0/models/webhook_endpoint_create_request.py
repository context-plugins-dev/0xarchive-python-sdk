from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_webhook_endpoint_create_request import FormatWebhookEndpointCreateRequestOrStr


class WebhookEndpointCreateRequest(SdkBaseModel):
    """A new delivery destination."""

    url: str
    """HTTPS destination that will receive deliveries. Destinations that resolve to a private or internal address are
    refused."""

    description: str = ""
    """Your own label for the endpoint."""

    format: Optional[FormatWebhookEndpointCreateRequestOrStr] = UNSET
    """Delivery format. Omit it to detect from the URL: a Discord webhook URL becomes ``discord``, a Slack
    incoming-webhook URL becomes ``slack``, anything else ``json``. Case-insensitive. Telegram endpoints are created by
    connecting a chat, not here."""


class WebhookEndpointCreateRequestDict(TypedDict):
    url: str
    description: NotRequired[str]
    format: NotRequired[FormatWebhookEndpointCreateRequestOrStr]
