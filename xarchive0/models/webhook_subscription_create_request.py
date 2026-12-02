from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_subscription_config import WebhookSubscriptionConfig, WebhookSubscriptionConfigDict


class WebhookSubscriptionCreateRequest(SdkBaseModel):
    """A new rule. The configuration is validated against the event type's catalog declaration before anything is
    stored. Send the configuration as ``filters`` or under its alias ``config`` (not both). Any other top-level key is
    refused with a 400 that names it."""

    endpoint_id: UUID
    """Endpoint that will receive this rule's deliveries."""

    event_type: str
    """Event type to subscribe to, from the catalog."""

    filters: Optional[WebhookSubscriptionConfig] = UNSET
    """Rule configuration. Omit it for an empty configuration."""

    config: Optional[WebhookSubscriptionConfig] = UNSET
    """Alias of ``filters``. Send one or the other."""


class WebhookSubscriptionCreateRequestDict(TypedDict):
    endpoint_id: UUID
    event_type: str
    filters: NotRequired[WebhookSubscriptionConfigDict]
    config: NotRequired[WebhookSubscriptionConfigDict]
