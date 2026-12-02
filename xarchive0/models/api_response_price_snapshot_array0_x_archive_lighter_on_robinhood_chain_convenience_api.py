from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .price_snapshot import PriceSnapshot, PriceSnapshotDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi(SdkBaseModel):
    """API response containing an array of price snapshots"""

    success: Optional[bool] = UNSET
    data: Optional[list[PriceSnapshot]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[PriceSnapshotDict]]
    meta: NotRequired[ResponseMetaDict]
