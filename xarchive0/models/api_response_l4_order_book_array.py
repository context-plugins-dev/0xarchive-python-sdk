from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .l4_order_book_snapshot import L4OrderBookSnapshot, L4OrderBookSnapshotDict


class ApiResponseL4OrderBookArray(SdkBaseModel):
    success: bool
    data: list[L4OrderBookSnapshot]
    meta: ApiMeta
    """Response metadata"""


class ApiResponseL4OrderBookArrayDict(TypedDict):
    success: bool
    data: list[L4OrderBookSnapshotDict]
    meta: ApiMetaDict
