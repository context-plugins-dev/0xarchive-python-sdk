from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .l3_order_book_snapshot import L3OrderBookSnapshot, L3OrderBookSnapshotDict


class ApiResponseL3OrderBook(SdkBaseModel):
    success: bool
    data: L3OrderBookSnapshot
    """Current or historical Lighter L3 orderbook snapshot."""

    meta: ApiMeta
    """Response metadata"""


class ApiResponseL3OrderBookDict(TypedDict):
    success: bool
    data: L3OrderBookSnapshotDict
    meta: ApiMetaDict
