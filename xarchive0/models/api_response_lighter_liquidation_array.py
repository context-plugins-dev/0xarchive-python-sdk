from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_liquidation import LighterLiquidation, LighterLiquidationDict
from .meta_api_response_lighter_liquidation_array import (
    MetaApiResponseLighterLiquidationArray,
    MetaApiResponseLighterLiquidationArrayDict,
)


class ApiResponseLighterLiquidationArray(SdkBaseModel):
    """API response containing an array of native Lighter liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[LighterLiquidation]] = UNSET
    meta: Optional[MetaApiResponseLighterLiquidationArray] = UNSET


class ApiResponseLighterLiquidationArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterLiquidationDict]]
    meta: NotRequired[MetaApiResponseLighterLiquidationArrayDict]
