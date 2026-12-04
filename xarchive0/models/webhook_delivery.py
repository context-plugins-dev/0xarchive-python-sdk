from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class WebhookDelivery(SdkBaseModel):
    """One delivery attempt record for one event to one endpoint. An event and an endpoint share a single row for their
    whole life, so a repeat delivery rewrites this record rather than adding another."""

    id: UUID
    """Delivery identifier."""

    event_id: UUID
    """Event identifier, stable across retries and repeat deliveries. Deduplicate on this in your receiver."""

    event_type: str
    """Event type delivered."""

    state: StateOrStr
    """``pending`` is queued or waiting to retry, ``delivered`` landed, ``failed`` is the last attempt's result, and
    ``exhausted`` means the retry window closed without success."""

    attempts: int
    """Attempts made so far."""

    last_status_code: OptionalNullable[int] = UNSET
    """HTTP status your receiver returned on the last attempt."""

    last_error: OptionalNullable[str] = UNSET
    """Why the last attempt failed. Null when it succeeded."""

    last_latency_ms: OptionalNullable[int] = UNSET
    """How long the last attempt took, in milliseconds."""

    next_attempt_at: RFC3339DateTime
    """When the next attempt is due."""

    delivered_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When the delivery landed. Null until it does."""

    created_at: RFC3339DateTime
    """When the delivery was queued. A repeat delivery resets this to the moment it was requested."""

    payload: dict[str, Any]
    """The event body as sent, including its ``id``, ``type``, ``schema_version``, ``observed_at`` and ``data``."""


class WebhookDeliveryDict(TypedDict):
    id: UUID
    event_id: UUID
    event_type: str
    state: StateOrStr
    attempts: int
    last_status_code: NotRequired[int | None]
    last_error: NotRequired[str | None]
    last_latency_ms: NotRequired[int | None]
    next_attempt_at: RFC3339DateTime
    delivered_at: NotRequired[RFC3339DateTime | None]
    created_at: RFC3339DateTime
    payload: dict[str, Any]
