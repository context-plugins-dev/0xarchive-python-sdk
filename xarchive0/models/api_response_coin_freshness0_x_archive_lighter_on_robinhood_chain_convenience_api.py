from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coin_freshness import CoinFreshness, CoinFreshnessDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi(SdkBaseModel):
    """API response wrapping coin freshness data"""

    success: Optional[bool] = UNSET
    data: Optional[CoinFreshness] = UNSET
    """Shared route-family freshness shape. Unsupported data-type buckets may be omitted; consult the operation
    description for each family."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[CoinFreshnessDict]
    meta: NotRequired[ResponseMetaDict]
