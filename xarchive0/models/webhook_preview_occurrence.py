from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WebhookPreviewOccurrence(SdkBaseModel):
    """One occurrence that would have been delivered, in the shape the delivered payload carries."""

    observed_at_estimate: RFC3339DateTime
    """The occurrence's own timestamp. A real delivery's ``observed_at`` is this plus the time it takes to see the
    occurrence."""

    data: dict[str, Any]
    """The occurrence body, the same ``data`` a delivery would carry."""


class WebhookPreviewOccurrenceDict(TypedDict):
    observed_at_estimate: RFC3339DateTime
    data: dict[str, Any]
