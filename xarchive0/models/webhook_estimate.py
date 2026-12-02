from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .webhook_estimate_basis import WebhookEstimateBasis, WebhookEstimateBasisDict
from .webhook_estimate_day_count import WebhookEstimateDayCount, WebhookEstimateDayCountDict
from .webhook_estimate_distribution import WebhookEstimateDistribution, WebhookEstimateDistributionDict
from .webhook_estimate_rung import WebhookEstimateRung, WebhookEstimateRungDict
from .webhook_preview_occurrence import WebhookPreviewOccurrence, WebhookPreviewOccurrenceDict
from .webhook_preview_window import WebhookPreviewWindow, WebhookPreviewWindowDict


class WebhookEstimate(SdkBaseModel):
    """How often a would-be subscription would have fired over the requested window. Nothing is stored and no delivery
    is sent."""

    event_type: str
    """Event type that was evaluated."""

    window: WebhookPreviewWindow
    """The window a preview vouches for. It can start later than the one that was asked for when a scan reached its row
    cap."""

    days: int
    """Days the answer covers. Shorter than requested when the event type carries a shorter cap."""

    total: int
    """Occurrences that would have been delivered across the window."""

    per_day: list[WebhookEstimateDayCount]
    """One entry per day, oldest first, zero filled. The last entry ends at the moment of the request."""

    per_day_p50: float
    """Median deliveries a day across the window."""

    per_day_max: int
    """Busiest day in the window."""

    primary_metric: OptionalNullable[str] = UNSET
    """The metric the ladder and the distribution are about. Null when the type has none."""

    ladder: list[WebhookEstimateRung]
    """Ascending. Empty when there is no primary metric."""

    distribution: Optional[WebhookEstimateDistribution] = UNSET
    """Quantiles of the primary metric. Null when the type has no primary metric or nothing matched."""

    sample: list[WebhookPreviewOccurrence]
    """Newest matches first, in the same shape the dry-run returns."""

    basis: WebhookEstimateBasis
    """How the estimate was produced, so the numbers can be read for what they are."""


class WebhookEstimateDict(TypedDict):
    event_type: str
    window: WebhookPreviewWindowDict
    days: int
    total: int
    per_day: list[WebhookEstimateDayCountDict]
    per_day_p50: float
    per_day_max: int
    primary_metric: NotRequired[str | None]
    ladder: list[WebhookEstimateRungDict]
    distribution: NotRequired[WebhookEstimateDistributionDict]
    sample: list[WebhookPreviewOccurrenceDict]
    basis: WebhookEstimateBasisDict
