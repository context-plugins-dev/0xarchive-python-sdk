from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lighter_liquidation_volume import LighterLiquidationVolume, LighterLiquidationVolumeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLighterLiquidationVolumeArray(SdkBaseModel):
    success: bool
    data: list[LighterLiquidationVolume]
    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLighterLiquidationVolumeArrayDict(TypedDict):
    success: bool
    data: list[LighterLiquidationVolumeDict]
    meta: ResponseMetaDict
