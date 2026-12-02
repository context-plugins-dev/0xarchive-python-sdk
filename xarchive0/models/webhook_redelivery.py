from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WebhookRedelivery(SdkBaseModel):
    """A past delivery queued for another attempt. The identifiers are unchanged, because the delivery is re-queued in
    place."""

    delivery_id: UUID
    """Delivery identifier, the same one that was asked for."""

    event_id: UUID
    """Event identifier, unchanged, so a receiver that already processed this event can deduplicate on it."""

    event_type: str
    """Event type being delivered again."""

    state: Literal["pending"] = "pending"
    """Always ``pending`` immediately after a repeat delivery is queued."""

    attempts: int
    """Attempt counter, restarted from zero."""

    next_attempt_at: RFC3339DateTime
    """When the attempt is due, which is immediately."""


class WebhookRedeliveryDict(TypedDict):
    delivery_id: UUID
    event_id: UUID
    event_type: str
    state: Literal["pending"]
    attempts: int
    next_attempt_at: RFC3339DateTime
