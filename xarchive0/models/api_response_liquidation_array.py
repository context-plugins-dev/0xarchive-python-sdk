from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation import Liquidation, LiquidationDict
from .meta1 import Meta1, Meta1Dict


class ApiResponseLiquidationArray(SdkBaseModel):
    """API response containing an array of liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[Liquidation]] = UNSET
    meta: Optional[Meta1] = UNSET


class ApiResponseLiquidationArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationDict]]
    meta: NotRequired[Meta1Dict]
