from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .liquidation_levels_data import LiquidationLevelsData, LiquidationLevelsDataDict


class ApiResponseLiquidationLevels(SdkBaseModel):
    """API response containing projected forced-liquidation levels for one snapshot."""

    success: Optional[bool] = UNSET
    data: Optional[LiquidationLevelsData] = UNSET
    """Projected forced-liquidation levels computed from clearinghouse positions and margin state (positions plus
    maintenance-margin tiers), aggregated into price buckets around the snapshot mark price. Snapshots are computed
    roughly every 5 minutes; snapshot_ts identifies the snapshot served."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseLiquidationLevelsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[LiquidationLevelsDataDict]
    meta: NotRequired[ApiMetaDict]
