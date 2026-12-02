from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.side0_x_archive_hip3_builder_perps_l4_order_book_api import Side0XArchiveHip3BuilderPerpsL4OrderBookApiOrStr


class L4Order(SdkBaseModel):
    """Individual resting order in a Hyperliquid-family L4 snapshot."""

    oid: int
    """Hyperliquid order identifier."""

    user_address: str
    """Address attributed to the resting order."""

    side: Side0XArchiveHip3BuilderPerpsL4OrderBookApiOrStr
    """Book side: B for bid or A for ask."""

    price: float
    """Venue-native resting order price."""

    size: float
    """Venue-native remaining order size."""

    timestamp: int
    """Queue-join timestamp in Unix epoch milliseconds; 0 when unknown."""


class L4OrderDict(TypedDict):
    oid: int
    user_address: str
    side: Side0XArchiveHip3BuilderPerpsL4OrderBookApiOrStr
    price: float
    size: float
    timestamp: int
