from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .l3_order_book_snapshot import L3OrderBookSnapshot, L3OrderBookSnapshotDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseL3OrderBookArray(SdkBaseModel):
    success: bool
    data: list[L3OrderBookSnapshot]
    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseL3OrderBookArrayDict(TypedDict):
    success: bool
    data: list[L3OrderBookSnapshotDict]
    meta: ResponseMetaDict
