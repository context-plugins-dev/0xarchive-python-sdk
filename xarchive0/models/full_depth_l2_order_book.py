from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .price_level import PriceLevel, PriceLevelDict


class FullDepthL2OrderBook(SdkBaseModel):
    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime
    """Snapshot timestamp (UTC)"""

    bids: list[PriceLevel]
    """Bid price levels (best bid first)"""

    asks: list[PriceLevel]
    """Ask price levels (best ask first)"""

    mid_price: Optional[str] = UNSET
    """Mid price (best bid + best ask) / 2"""

    spread: Optional[str] = UNSET
    """Spread in absolute terms (best ask - best bid)"""

    spread_bps: Optional[str] = UNSET
    """Spread in basis points"""

    bid_levels: Optional[int] = UNSET
    """Total bid price levels available before any depth truncation"""

    ask_levels: Optional[int] = UNSET
    """Total ask price levels available before any depth truncation"""

    total_bid_size: Optional[float] = UNSET
    """Aggregate bid size across the available full-depth L2 book"""

    total_ask_size: Optional[float] = UNSET
    """Aggregate ask size across the available full-depth L2 book"""


class FullDepthL2OrderBookDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime
    bids: list[PriceLevelDict]
    asks: list[PriceLevelDict]
    mid_price: NotRequired[str]
    spread: NotRequired[str]
    spread_bps: NotRequired[str]
    bid_levels: NotRequired[int]
    ask_levels: NotRequired[int]
    total_bid_size: NotRequired[float]
    total_ask_size: NotRequired[float]
