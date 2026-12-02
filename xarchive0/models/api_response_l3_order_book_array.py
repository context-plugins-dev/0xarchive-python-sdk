from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .l3_order_book_snapshot import L3OrderBookSnapshot, L3OrderBookSnapshotDict


class ApiResponseL3OrderBookArray(SdkBaseModel):
    success: bool
    data: list[L3OrderBookSnapshot]
    meta: ApiMeta
    """Response metadata"""


class ApiResponseL3OrderBookArrayDict(TypedDict):
    success: bool
    data: list[L3OrderBookSnapshotDict]
    meta: ApiMetaDict
