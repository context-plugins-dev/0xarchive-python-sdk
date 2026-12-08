from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_volume import LiquidationVolume, LiquidationVolumeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLiquidationVolumeArray(SdkBaseModel):
    """API response containing an array of aggregated liquidation volumes"""

    success: Optional[bool] = UNSET
    data: Optional[list[LiquidationVolume]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLiquidationVolumeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationVolumeDict]]
    meta: NotRequired[ResponseMetaDict]
