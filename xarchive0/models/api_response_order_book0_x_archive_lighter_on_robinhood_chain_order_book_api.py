from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .order_book import OrderBook, OrderBookDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[OrderBook] = UNSET
    """L2 order book snapshot"""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[OrderBookDict]
    meta: NotRequired[ResponseMetaDict]
