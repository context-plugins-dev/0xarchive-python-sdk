from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.timestamp import Timestamp, TimestampDict


class LighterLiquidationVolume(SdkBaseModel):
    """One Lighter liquidation volume bucket. Lighter and Lighter on Robinhood Chain report the total only (no long and
    short split)."""

    symbol: str
    timestamp: Timestamp
    """Bucket start (UTC). By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an RFC 3339
    UTC string with millisecond precision, and the integer moves to ``timestamp_ms``."""

    timestamp_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``timestamp`` as Unix milliseconds."""

    total_usd: float
    """Liquidated notional in the bucket, USD."""

    count: int
    """Liquidations in the bucket."""


class LighterLiquidationVolumeDict(TypedDict):
    symbol: str
    timestamp: TimestampDict
    timestamp_ms: NotRequired[int]
    total_usd: float
    count: int
