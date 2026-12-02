from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .order_book import OrderBook, OrderBookDict


class ApiResponseOrderBook(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[OrderBook] = UNSET
    """L2 order book snapshot"""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseOrderBookDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[OrderBookDict]
    meta: NotRequired[ApiMetaDict]
