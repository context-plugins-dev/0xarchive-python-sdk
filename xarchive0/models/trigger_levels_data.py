from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trigger_level import TriggerLevel, TriggerLevelDict


class TriggerLevelsData(SdkBaseModel):
    """Currently pending stop-loss and take-profit trigger orders grouped into price buckets around the current mid/mark
    price. Voluntary trigger orders, not projected forced liquidations."""

    mid_price: float
    """Current mid/mark price, center of the requested range."""

    as_of: str
    """UTC RFC3339 server time the pending-trigger state was read. The map is current-state; use this to detect
    staleness."""

    total_bid_size: float
    """Total pending bid size across the returned window."""

    total_ask_size: float
    """Total pending ask size across the returned window."""

    levels: list[TriggerLevel]


class TriggerLevelsDataDict(TypedDict):
    mid_price: float
    as_of: str
    total_bid_size: float
    total_ask_size: float
    levels: list[TriggerLevelDict]
