from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .l4_order_book_snapshot import L4OrderBookSnapshot, L4OrderBookSnapshotDict


class ApiResponseL4OrderBook(SdkBaseModel):
    success: bool
    data: L4OrderBookSnapshot
    """Current or reconstructed Hyperliquid-family L4 orderbook snapshot."""

    meta: ApiMeta
    """Response metadata"""


class ApiResponseL4OrderBookDict(TypedDict):
    success: bool
    data: L4OrderBookSnapshotDict
    meta: ApiMetaDict
