from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.side0_xarchive_hip3_builder_perps_l4_order_book_api import Side0XarchiveHip3BuilderPerpsL4OrderBookApiOrStr
from .unions.timestamp0_xarchive_hip3_builder_perps_l4_order_book_api import (
    Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApi,
    Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApiDict,
)


class L4Order(SdkBaseModel):
    """Individual resting order in a Hyperliquid-family L4 snapshot."""

    oid: int
    """Hyperliquid order identifier."""

    user_address: str
    """Address attributed to the resting order."""

    side: Side0XarchiveHip3BuilderPerpsL4OrderBookApiOrStr
    """Book side: B for bid or A for ask."""

    price: float
    """Venue-native resting order price."""

    size: float
    """Venue-native remaining order size."""

    timestamp: Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApi
    """Queue-join time: when the order joined the queue at its price. By default an integer, Unix milliseconds. ``0``
    when unknown. With ``0xArchive-Version: 2026-10-01`` an RFC 3339 UTC string with millisecond precision (``null``
    when unknown), and the integer moves to ``timestamp_ms``."""

    timestamp_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``timestamp`` as Unix milliseconds. ``0`` means unknown."""


class L4OrderDict(TypedDict):
    oid: int
    user_address: str
    side: Side0XarchiveHip3BuilderPerpsL4OrderBookApiOrStr
    price: float
    size: float
    timestamp: Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApiDict
    timestamp_ms: NotRequired[int]
