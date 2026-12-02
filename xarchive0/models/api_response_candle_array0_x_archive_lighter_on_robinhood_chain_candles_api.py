from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .candle import Candle, CandleDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi(SdkBaseModel):
    """API response containing an array of candle data"""

    success: Optional[bool] = UNSET
    data: Optional[list[Candle]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[CandleDict]]
    meta: NotRequired[ResponseMetaDict]
