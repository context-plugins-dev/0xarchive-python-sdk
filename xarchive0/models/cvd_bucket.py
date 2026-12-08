from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.timestamp import Timestamp, TimestampDict


class CvdBucket(SdkBaseModel):
    """Cumulative volume delta bucket."""

    timestamp: Timestamp
    """Bucket open time (UTC). By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an RFC
    3339 UTC string with millisecond precision, and the integer moves to ``timestamp_ms``."""

    timestamp_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``timestamp`` as Unix milliseconds."""

    buy_volume: float
    """Buy-side volume for the bucket."""

    sell_volume: float
    """Sell-side volume for the bucket."""

    delta: float
    """buy_volume minus sell_volume for this bucket."""

    cumulative_delta: float
    """Running total of ``delta`` from the first bucket of this response. It restarts on every page, so rebuild it from
    ``delta`` when joining pages."""


class CvdBucketDict(TypedDict):
    timestamp: TimestampDict
    timestamp_ms: NotRequired[int]
    buy_volume: float
    sell_volume: float
    delta: float
    cumulative_delta: float
