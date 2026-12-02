from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .trade import Trade, TradeDict


class ApiResponseTradeArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[Trade]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseTradeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[TradeDict]]
    meta: NotRequired[ApiMetaDict]
