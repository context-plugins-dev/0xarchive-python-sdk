from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_level_bucket import LiquidationLevelBucket, LiquidationLevelBucketDict


class LiquidationLevelsHistoryItem(SdkBaseModel):
    """One historical liquidation-levels snapshot. levels is omitted when summary=true."""

    snapshot_ts: str
    """UTC snapshot time. By default a UTC string in ``YYYY-MM-DD HH:MM:SS.mmm`` form. With ``0xArchive-Version:
    2026-10-01`` an RFC 3339 UTC string with millisecond precision, and ``snapshot_ts_ms`` carries the instant as Unix
    milliseconds."""

    snapshot_ts_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``snapshot_ts`` as Unix milliseconds."""

    block_number: int
    mid_price: float
    total_long: float
    total_short: float
    flagged_notional: float
    levels: Optional[list[LiquidationLevelBucket]] = UNSET


class LiquidationLevelsHistoryItemDict(TypedDict):
    snapshot_ts: str
    snapshot_ts_ms: NotRequired[int]
    block_number: int
    mid_price: float
    total_long: float
    total_short: float
    flagged_notional: float
    levels: NotRequired[list[LiquidationLevelBucketDict]]
