from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.format0_x_archive_webhooks_endpoints_api import Format0XArchiveWebhooksEndpointsApiOrStr
from .enums.status0_x_archive_webhooks_endpoints_api import Status0XArchiveWebhooksEndpointsApiOrStr


class WebhookEndpointCreated(SdkBaseModel):
    """A newly created endpoint, including the signing secret. This is one of the two responses that carry the secret;
    the other is a rotation. Store it now, because it is not shown again."""

    id: UUID
    """Endpoint identifier."""

    url: str
    """HTTPS destination that receives deliveries."""

    description: str
    """Your own label for the endpoint."""

    format: Format0XArchiveWebhooksEndpointsApiOrStr
    """How deliveries are rendered. ``json``: the signed JSON envelope (``WebhookDeliveryEnvelope``). ``discord`` and
    ``slack``: a chat message in that service's webhook format, still signed. ``telegram``: a message posted to a
    connected Telegram chat; Telegram endpoints are created by connecting a chat, not by URL, and their deliveries carry
    no signature."""

    status: Status0XArchiveWebhooksEndpointsApiOrStr
    """``active`` is serving. ``auto_disabled`` means a long run of failed deliveries switched it off; bring it back
    with the enable route, which also resets the failure count. ``disabled`` is reserved."""

    consecutive_failures: int
    """Failed attempts since the last success. Resets to zero on a delivery that lands."""

    created_at: RFC3339DateTime
    """When the endpoint was created."""

    secret: str
    """Signing secret for this endpoint. Every delivery is signed with it, and your receiver verifies the signature
    against it."""


class WebhookEndpointCreatedDict(TypedDict):
    id: UUID
    url: str
    description: str
    format: Format0XArchiveWebhooksEndpointsApiOrStr
    status: Status0XArchiveWebhooksEndpointsApiOrStr
    consecutive_failures: int
    created_at: RFC3339DateTime
    secret: str
