from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookEstimateDistribution(SdkBaseModel):
    """Quantiles of the primary metric over the matched occurrences, for choosing a threshold against real history."""

    n: int
    """Occurrences the quantiles are computed over."""

    p50: float
    """Median."""

    p90: float
    """90th percentile."""

    p99: float
    """99th percentile."""

    max: float
    """Largest value seen."""


class WebhookEstimateDistributionDict(TypedDict):
    n: int
    p50: float
    p90: float
    p99: float
    max: float
