from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_volume import LiquidationVolume, LiquidationVolumeDict
from .meta import Meta, MetaDict


class ApiResponseLiquidationVolumeArray(SdkBaseModel):
    """API response containing an array of aggregated liquidation volumes"""

    success: Optional[bool] = UNSET
    data: Optional[list[LiquidationVolume]] = UNSET
    meta: Optional[Meta] = UNSET


class ApiResponseLiquidationVolumeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationVolumeDict]]
    meta: NotRequired[MetaDict]
