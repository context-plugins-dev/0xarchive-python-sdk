from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.side import SideOrStr


class L2OrderBookDiff(SdkBaseModel):
    """Full-depth L2 aggregate diff event derived from L4 deltas"""

    timestamp: RFC3339DateTime
    """Time of the block that produced the diff (UTC). Diffs stored before the 2026-11-14 release can share one time for
    every diff written in the same minute."""

    block_number: int
    """Hyperliquid block number for the diff event"""

    side: SideOrStr
    """Book side: B for bid, A for ask"""

    price: float
    """Price level changed by this diff"""

    size: float
    """Aggregate size at the price level after the diff"""

    count: int
    """Number of orders at the price level after the diff"""


class L2OrderBookDiffDict(TypedDict):
    timestamp: RFC3339DateTime
    block_number: int
    side: SideOrStr
    price: float
    size: float
    count: int
