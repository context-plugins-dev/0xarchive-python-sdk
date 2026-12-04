from __future__ import annotations

from typing import Any
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class WebhookDeliveryEnvelope(SdkBaseModel):
    """Body of a webhook delivery to a ``json`` endpoint. The same ``id`` is sent on every retry and redelivery of the
    event; use it (or the ``0xa-event-id`` header) to deduplicate. Delivery is at least once."""

    id: UUID
    """Event identifier, stable across retries and redeliveries. Equals the ``0xa-event-id`` header."""

    type_: str = Field(alias="type")
    """Event type from the catalog. Equals the ``0xa-event-type`` header."""

    schema_version: int
    """Version of the ``data`` shape for this event type."""

    observed_at: RFC3339DateTime
    """When the event was detected."""

    late_ms: OptionalNullable[int] = UNSET
    """How long after the underlying occurrence the event was detected, in milliseconds. Null when the occurrence
    carries no timestamp; absent on test, export and some operational events."""

    late: Optional[bool] = UNSET
    """True when ``late_ms`` exceeds ten minutes. Absent where ``late_ms`` is absent."""

    data: dict[str, Any]
    """Event payload. Its fields are the metrics the catalog declares for the event type."""


class WebhookDeliveryEnvelopeDict(TypedDict):
    id: UUID
    type_: str
    schema_version: int
    observed_at: RFC3339DateTime
    late_ms: NotRequired[int | None]
    late: NotRequired[bool]
    data: dict[str, Any]
