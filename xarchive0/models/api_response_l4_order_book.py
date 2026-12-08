from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .l4_order_book_snapshot import L4OrderBookSnapshot, L4OrderBookSnapshotDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseL4OrderBook(SdkBaseModel):
    success: bool
    data: L4OrderBookSnapshot
    """Current or reconstructed Hyperliquid-family L4 orderbook snapshot."""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseL4OrderBookDict(TypedDict):
    success: bool
    data: L4OrderBookSnapshotDict
    meta: ResponseMetaDict
