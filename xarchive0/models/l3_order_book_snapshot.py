from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .l3_order import L3Order, L3OrderDict


class L3OrderBookSnapshot(SdkBaseModel):
    """Current or historical Lighter L3 orderbook snapshot."""

    coin: str
    """Lighter trading pair symbol."""

    timestamp: RFC3339DateTime
    """Snapshot timestamp in UTC."""

    orders: list[L3Order]
    """Individual resting orders in the served L3 view."""

    bid_count: int
    """Bid order count for the stored checkpoint view."""

    ask_count: int
    """Ask order count for the stored checkpoint view."""

    total_bid_size: float
    """Aggregate remaining venue-native size across bids."""

    total_ask_size: float
    """Aggregate remaining venue-native size across asks."""

    mid_price: str | None
    """Mid price as a decimal string when both sides are present; null otherwise."""

    spread: str | None
    """Absolute spread as a decimal string when both sides are present; null otherwise."""

    spread_bps: str | None
    """Spread in basis points as a decimal string when both sides are present; null otherwise."""

    truncated: bool
    """True when the stored checkpoint reached the 250-orders-per-side ingestion cap."""


class L3OrderBookSnapshotDict(TypedDict):
    coin: str
    timestamp: RFC3339DateTime
    orders: list[L3OrderDict]
    bid_count: int
    ask_count: int
    total_bid_size: float
    total_ask_size: float
    mid_price: str | None
    spread: str | None
    spread_bps: str | None
    truncated: bool
