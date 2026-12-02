from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookEstimateRung(SdkBaseModel):
    """One rung of the threshold ladder: the daily rate the same configuration would have had at a different
    threshold."""

    value: float
    """Threshold on the primary metric."""

    per_day: float
    """Deliveries a day at that threshold, everything else unchanged."""


class WebhookEstimateRungDict(TypedDict):
    value: float
    per_day: float
