from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class WebhookEstimateDayCount(SdkBaseModel):
    """One 24 hour bin of the estimate window."""

    date: Date
    """UTC date the bin ends on."""

    count: int
    """Occurrences that would have been delivered in the bin."""


class WebhookEstimateDayCountDict(TypedDict):
    date: Date
    count: int
