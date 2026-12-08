from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .l4_order import L4Order, L4OrderDict


class L4OrderBookSnapshot(SdkBaseModel):
    """Current or reconstructed Hyperliquid-family L4 orderbook snapshot."""

    coin: str
    """Trading pair or market symbol."""

    timestamp: RFC3339DateTime
    """Time of the book (UTC). The latest book carries the block time of the last block applied to it; a book read at a
    requested ``timestamp`` carries that instant."""

    checkpoint_timestamp: RFC3339DateTime
    """Timestamp of the checkpoint used for this snapshot."""

    diffs_applied: int
    """Number of L4 diffs applied after the checkpoint."""

    last_block_number: int
    """Last Hyperliquid block represented by this snapshot."""

    bids: list[L4Order]
    """Bid-side resting orders, best price first."""

    asks: list[L4Order]
    """Ask-side resting orders, best price first."""

    bid_count: int
    """Number of bid orders in the full stored/reconstructed checkpoint before optional depth truncates returned
    bids/asks."""

    ask_count: int
    """Number of ask orders in the full stored/reconstructed checkpoint before optional depth truncates returned
    bids/asks."""

    total_bid_size: float
    """Aggregate venue-native bid size in the full stored/reconstructed checkpoint before optional depth truncates
    returned bids/asks."""

    total_ask_size: float
    """Aggregate venue-native ask size in the full stored/reconstructed checkpoint before optional depth truncates
    returned bids/asks."""

    is_crossed: Optional[bool] = UNSET
    """True only when a reconstructed historical book has best bid greater than or equal to best ask; omitted for clean
    snapshots."""


class L4OrderBookSnapshotDict(TypedDict):
    coin: str
    timestamp: RFC3339DateTime
    checkpoint_timestamp: RFC3339DateTime
    diffs_applied: int
    last_block_number: int
    bids: list[L4OrderDict]
    asks: list[L4OrderDict]
    bid_count: int
    ask_count: int
    total_bid_size: float
    total_ask_size: float
    is_crossed: NotRequired[bool]
