from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trigger_level import TriggerLevel, TriggerLevelDict


class TriggerLevelsData(SdkBaseModel):
    """Currently pending stop-loss and take-profit trigger orders grouped into price buckets around the current mid/mark
    price. Voluntary trigger orders, not projected forced liquidations."""

    mid_price: float
    """Current mid/mark price, center of the requested range."""

    as_of: str | None
    """Block time (UTC, RFC 3339 with milliseconds) of the newest trigger-order event the map reflects. A cached answer
    keeps the time of the data it was built from; an answer served while the live trigger book re-syncs also carries
    ``meta.stale: true`` and repeats this time in ``meta.as_of``, which is absent when the time is unknown. Never the
    request time. ``null`` when unknown. The map is current-state; use this to detect staleness."""

    as_of_block: int | None
    """Last Hyperliquid block the map reflects. It can be later than the block of the ``as_of`` event when no trigger
    order on this venue changed in the blocks after it. ``null`` when unknown."""

    total_bid_size: float
    """Total pending bid size across the returned window."""

    total_ask_size: float
    """Total pending ask size across the returned window."""

    levels: list[TriggerLevel]


class TriggerLevelsDataDict(TypedDict):
    mid_price: float
    as_of: str | None
    as_of_block: int | None
    total_bid_size: float
    total_ask_size: float
    levels: list[TriggerLevelDict]
