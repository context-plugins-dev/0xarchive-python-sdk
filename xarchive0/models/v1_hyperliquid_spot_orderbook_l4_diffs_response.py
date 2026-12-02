from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datum0_x_archive_hyperliquid_spot_api import (
    Datum0XArchiveHyperliquidSpotApi,
    Datum0XArchiveHyperliquidSpotApiDict,
)
from .meta0_x_archive_hip3_builder_perps_l4_order_book_api import (
    Meta0XArchiveHip3BuilderPerpsL4OrderBookApi,
    Meta0XArchiveHip3BuilderPerpsL4OrderBookApiDict,
)


class V1HyperliquidSpotOrderbookL4DiffsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[Datum0XArchiveHyperliquidSpotApi]] = UNSET
    meta: Optional[Meta0XArchiveHip3BuilderPerpsL4OrderBookApi] = UNSET


class V1HyperliquidSpotOrderbookL4DiffsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Datum0XArchiveHyperliquidSpotApiDict]]
    meta: NotRequired[Meta0XArchiveHip3BuilderPerpsL4OrderBookApiDict]
