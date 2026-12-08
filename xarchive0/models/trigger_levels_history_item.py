from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trigger_level import TriggerLevel, TriggerLevelDict


class TriggerLevelsHistoryItem(SdkBaseModel):
    """One historical trigger-levels snapshot (15-minute cadence). levels is omitted when summary=true."""

    snapshot_ts: str
    """UTC snapshot time. By default a UTC string in ``YYYY-MM-DD HH:MM:SS.mmm`` form. With ``0xArchive-Version:
    2026-10-01`` an RFC 3339 UTC string with millisecond precision, and ``snapshot_ts_ms`` carries the instant as Unix
    milliseconds."""

    snapshot_ts_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``snapshot_ts`` as Unix milliseconds."""

    mid_price: float
    total_bid_size: float
    total_ask_size: float
    levels: Optional[list[TriggerLevel]] = UNSET


class TriggerLevelsHistoryItemDict(TypedDict):
    snapshot_ts: str
    snapshot_ts_ms: NotRequired[int]
    mid_price: float
    total_bid_size: float
    total_ask_size: float
    levels: NotRequired[list[TriggerLevelDict]]
