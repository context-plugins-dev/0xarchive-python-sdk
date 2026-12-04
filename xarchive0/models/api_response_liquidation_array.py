from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation import Liquidation, LiquidationDict
from .meta_api_response_liquidation_array import MetaApiResponseLiquidationArray, MetaApiResponseLiquidationArrayDict


class ApiResponseLiquidationArray(SdkBaseModel):
    """API response containing an array of liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[Liquidation]] = UNSET
    meta: Optional[MetaApiResponseLiquidationArray] = UNSET


class ApiResponseLiquidationArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationDict]]
    meta: NotRequired[MetaApiResponseLiquidationArrayDict]
