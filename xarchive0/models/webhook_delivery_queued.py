from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookDeliveryQueued(SdkBaseModel):
    """A delivery that has just been queued."""

    delivery_id: UUID
    """Delivery identifier. Read it back from the endpoint's delivery log."""

    event_id: UUID
    """Event identifier carried in the delivered payload."""


class WebhookDeliveryQueuedDict(TypedDict):
    delivery_id: UUID
    event_id: UUID
