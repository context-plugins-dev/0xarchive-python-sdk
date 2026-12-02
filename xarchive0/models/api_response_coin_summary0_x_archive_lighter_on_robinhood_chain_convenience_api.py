from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coin_summary import CoinSummary, CoinSummaryDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi(SdkBaseModel):
    """API response wrapping a market summary"""

    success: Optional[bool] = UNSET
    data: Optional[CoinSummary] = UNSET
    """Shared market-summary shape. Route families omit unsupported optional fields; consult the operation description
    for family-specific applicability."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[CoinSummaryDict]
    meta: NotRequired[ResponseMetaDict]
