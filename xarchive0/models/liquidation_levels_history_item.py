from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_level_bucket import LiquidationLevelBucket, LiquidationLevelBucketDict


class LiquidationLevelsHistoryItem(SdkBaseModel):
    """One historical liquidation-levels snapshot. levels is omitted when summary=true."""

    snapshot_ts: str
    block_number: int
    mid_price: float
    total_long: float
    total_short: float
    flagged_notional: float
    levels: Optional[list[LiquidationLevelBucket]] = UNSET


class LiquidationLevelsHistoryItemDict(TypedDict):
    snapshot_ts: str
    block_number: int
    mid_price: float
    total_long: float
    total_short: float
    flagged_notional: float
    levels: NotRequired[list[LiquidationLevelBucketDict]]
