from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .spot_pair import SpotPair, SpotPairDict


class ApiResponseSpotPair(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[SpotPair] = UNSET
    """Hyperliquid Spot pair metadata."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseSpotPairDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[SpotPairDict]
    meta: NotRequired[ResponseMetaDict]
