from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation import Liquidation, LiquidationDict
from .meta0_x_archive_hyperliquid_liquidations_api import (
    Meta0XArchiveHyperliquidLiquidationsApi,
    Meta0XArchiveHyperliquidLiquidationsApiDict,
)


class ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi(SdkBaseModel):
    """API response containing an array of liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[Liquidation]] = UNSET
    meta: Optional[Meta0XArchiveHyperliquidLiquidationsApi] = UNSET


class ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationDict]]
    meta: NotRequired[Meta0XArchiveHyperliquidLiquidationsApiDict]
