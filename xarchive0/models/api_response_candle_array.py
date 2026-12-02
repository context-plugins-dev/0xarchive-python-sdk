from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .candle import Candle, CandleDict
from .meta import Meta, MetaDict


class ApiResponseCandleArray(SdkBaseModel):
    """API response containing an array of candle data"""

    success: Optional[bool] = UNSET
    data: Optional[list[Candle]] = UNSET
    meta: Optional[Meta] = UNSET


class ApiResponseCandleArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[CandleDict]]
    meta: NotRequired[MetaDict]
