from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .full_depth_l2_order_book import FullDepthL2OrderBook, FullDepthL2OrderBookDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseFullDepthL2OrderBookArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[FullDepthL2OrderBook]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseFullDepthL2OrderBookArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[FullDepthL2OrderBookDict]]
    meta: NotRequired[ResponseMetaDict]
