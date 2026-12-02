from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .full_depth_l2_order_book import FullDepthL2OrderBook, FullDepthL2OrderBookDict


class ApiResponseFullDepthL2OrderBook(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[FullDepthL2OrderBook] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseFullDepthL2OrderBookDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[FullDepthL2OrderBookDict]
    meta: NotRequired[ApiMetaDict]
