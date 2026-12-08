from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta0_xarchive_hip3_builder_perps_l4_order_book_api import (
    Meta0XarchiveHip3BuilderPerpsL4OrderBookApi,
    Meta0XarchiveHip3BuilderPerpsL4OrderBookApiDict,
)


class V1HyperliquidHip4OrdersHistoryResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[dict[str, Any]]] = UNSET
    meta: Optional[Meta0XarchiveHip3BuilderPerpsL4OrderBookApi] = UNSET


class V1HyperliquidHip4OrdersHistoryResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[dict[str, Any]]]
    meta: NotRequired[Meta0XarchiveHip3BuilderPerpsL4OrderBookApiDict]
