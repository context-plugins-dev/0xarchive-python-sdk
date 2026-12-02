from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datum import Datum, DatumDict
from .meta0_x_archive_hip3_builder_perps_l4_order_book_api import (
    Meta0XArchiveHip3BuilderPerpsL4OrderBookApi,
    Meta0XArchiveHip3BuilderPerpsL4OrderBookApiDict,
)


class V1HyperliquidHip3OrderbookL4DiffsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[Datum]] = UNSET
    meta: Optional[Meta0XArchiveHip3BuilderPerpsL4OrderBookApi] = UNSET


class V1HyperliquidHip3OrderbookL4DiffsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[DatumDict]]
    meta: NotRequired[Meta0XArchiveHip3BuilderPerpsL4OrderBookApiDict]
