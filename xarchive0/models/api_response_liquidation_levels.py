from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_levels_data import LiquidationLevelsData, LiquidationLevelsDataDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLiquidationLevels(SdkBaseModel):
    """API response containing projected forced-liquidation levels for one snapshot."""

    success: Optional[bool] = UNSET
    data: Optional[LiquidationLevelsData] = UNSET
    """Projected forced-liquidation levels computed from clearinghouse positions and margin state (positions plus
    maintenance-margin tiers), aggregated into price buckets around the snapshot mark price. Snapshots are computed
    roughly every 5 minutes; snapshot_ts identifies the snapshot served."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLiquidationLevelsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[LiquidationLevelsDataDict]
    meta: NotRequired[ResponseMetaDict]
