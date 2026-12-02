from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .order_book import OrderBook, OrderBookDict


class ApiResponseOrderBookArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[OrderBook]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseOrderBookArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[OrderBookDict]]
    meta: NotRequired[ApiMetaDict]
