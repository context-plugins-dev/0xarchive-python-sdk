from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.diff_type import DiffTypeOrStr
from .enums.side20_x_archive_hyperliquid_spot_api import Side20XArchiveHyperliquidSpotApiOrStr


class Datum0XArchiveHyperliquidSpotApi(SdkBaseModel):
    """A single L4 order book diff event."""

    timestamp: Optional[int] = UNSET
    """Event time in epoch milliseconds."""

    block_number: Optional[int] = UNSET
    """Hyperliquid block number of the event."""

    seq: Optional[int] = UNSET
    """Within-block sequence number."""

    oid: Optional[int] = UNSET
    """Order ID."""

    user_address: Optional[str] = UNSET
    """Address that owns the order."""

    coin: Optional[str] = UNSET
    side: Optional[Side20XArchiveHyperliquidSpotApiOrStr] = UNSET
    """B = bid, A = ask."""

    price: Optional[float] = UNSET
    diff_type: Optional[DiffTypeOrStr] = UNSET
    """new = order joined the book, update = resting size changed, remove = filled or canceled."""

    new_size: OptionalNullable[float] = UNSET
    """Resting size after the event; null on remove."""

    insert_before: OptionalNullable[int] = UNSET
    """ALO queue priority: the resting order ID this new order is inserted ahead of within its price level. null or
    absent means the order was appended at the queue tail. Populated on data from 2026-07-21 onward; absent on earlier
    history."""


class Datum0XArchiveHyperliquidSpotApiDict(TypedDict):
    timestamp: NotRequired[int]
    block_number: NotRequired[int]
    seq: NotRequired[int]
    oid: NotRequired[int]
    user_address: NotRequired[str]
    coin: NotRequired[str]
    side: NotRequired[Side20XArchiveHyperliquidSpotApiOrStr]
    price: NotRequired[float]
    diff_type: NotRequired[DiffTypeOrStr]
    new_size: NotRequired[float | None]
    insert_before: NotRequired[int | None]
