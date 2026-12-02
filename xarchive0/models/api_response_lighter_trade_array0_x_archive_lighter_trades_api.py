from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_trade0_x_archive_lighter_trades_api import (
    LighterTrade0XArchiveLighterTradesApi,
    LighterTrade0XArchiveLighterTradesApiDict,
)
from .meta0_x_archive_lighter_trades_api import Meta0XArchiveLighterTradesApi, Meta0XArchiveLighterTradesApiDict


class ApiResponseLighterTradeArray0XArchiveLighterTradesApi(SdkBaseModel):
    """API response containing an array of Lighter trades. History responses serve canonical rows only and clamp ``end``
    to ``finalized_through``; ``/recent`` responses serve preliminary rows and report ``preliminary_row_count``."""

    success: Optional[bool] = UNSET
    data: Optional[list[LighterTrade0XArchiveLighterTradesApi]] = UNSET
    meta: Optional[Meta0XArchiveLighterTradesApi] = UNSET


class ApiResponseLighterTradeArray0XArchiveLighterTradesApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterTrade0XArchiveLighterTradesApiDict]]
    meta: NotRequired[Meta0XArchiveLighterTradesApiDict]
