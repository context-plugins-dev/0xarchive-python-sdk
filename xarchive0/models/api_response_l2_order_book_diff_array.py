from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .l2_order_book_diff import L2OrderBookDiff, L2OrderBookDiffDict


class ApiResponseL2OrderBookDiffArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[L2OrderBookDiff]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseL2OrderBookDiffArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[L2OrderBookDiffDict]]
    meta: NotRequired[ApiMetaDict]
