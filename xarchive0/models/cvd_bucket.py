from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CvdBucket(SdkBaseModel):
    """Cumulative volume delta bucket."""

    timestamp: int
    """Bucket timestamp in Unix milliseconds."""

    buy_volume: float
    """Buy-side volume for the bucket."""

    sell_volume: float
    """Sell-side volume for the bucket."""

    delta: float
    """buy_volume minus sell_volume for this bucket."""

    cumulative_delta: float
    """Running cumulative delta over the returned window."""


class CvdBucketDict(TypedDict):
    timestamp: int
    buy_volume: float
    sell_volume: float
    delta: float
    cumulative_delta: float
