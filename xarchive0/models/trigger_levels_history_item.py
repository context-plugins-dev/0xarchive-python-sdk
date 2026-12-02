from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trigger_level import TriggerLevel, TriggerLevelDict


class TriggerLevelsHistoryItem(SdkBaseModel):
    """One historical trigger-levels snapshot (15-minute cadence). levels is omitted when summary=true."""

    snapshot_ts: str
    mid_price: float
    total_bid_size: float
    total_ask_size: float
    levels: Optional[list[TriggerLevel]] = UNSET


class TriggerLevelsHistoryItemDict(TypedDict):
    snapshot_ts: str
    mid_price: float
    total_bid_size: float
    total_ask_size: float
    levels: NotRequired[list[TriggerLevelDict]]
