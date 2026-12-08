from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .spot_freshness import SpotFreshness, SpotFreshnessDict


class ApiResponseSpotFreshness(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[SpotFreshness] = UNSET
    """Freshness state for a Hyperliquid Spot pair."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseSpotFreshnessDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[SpotFreshnessDict]
    meta: NotRequired[ResponseMetaDict]
