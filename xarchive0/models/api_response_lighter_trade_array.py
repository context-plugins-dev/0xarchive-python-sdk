from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_trade import LighterTrade, LighterTradeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLighterTradeArray(SdkBaseModel):
    """API response containing an array of Lighter trades. History responses serve canonical rows only and clamp ``end``
    to ``finalized_through``; ``/recent`` responses serve preliminary rows and report ``preliminary_row_count``."""

    success: Optional[bool] = UNSET
    data: Optional[list[LighterTrade]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLighterTradeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterTradeDict]]
    meta: NotRequired[ResponseMetaDict]
