from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_liquidation import LighterLiquidation, LighterLiquidationDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLighterLiquidationArray(SdkBaseModel):
    """API response containing an array of native Lighter liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[LighterLiquidation]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLighterLiquidationArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterLiquidationDict]]
    meta: NotRequired[ResponseMetaDict]
