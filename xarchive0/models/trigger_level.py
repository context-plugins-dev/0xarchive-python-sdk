from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TriggerLevel(SdkBaseModel):
    """Aggregated currently open trigger orders at one rounded price bucket."""

    price_bucket: float
    """Rounded trigger price bucket."""

    bid_count: int
    """Number of bid-side trigger orders in the bucket."""

    bid_size: float
    """Bid-side trigger size in the bucket."""

    ask_count: int
    """Number of ask-side trigger orders in the bucket."""

    ask_size: float
    """Ask-side trigger size in the bucket."""


class TriggerLevelDict(TypedDict):
    price_bucket: float
    bid_count: int
    bid_size: float
    ask_count: int
    ask_size: float
