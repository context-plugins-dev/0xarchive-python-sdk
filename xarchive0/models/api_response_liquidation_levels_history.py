from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .liquidation_levels_history_item import LiquidationLevelsHistoryItem, LiquidationLevelsHistoryItemDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLiquidationLevelsHistory(SdkBaseModel):
    """Paginated historical liquidation-levels snapshots, ascending by snapshot_ts. When a page is full,
    meta.next_cursor carries the cursor for the next page."""

    success: Optional[bool] = UNSET
    data: Optional[list[LiquidationLevelsHistoryItem]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLiquidationLevelsHistoryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationLevelsHistoryItemDict]]
    meta: NotRequired[ResponseMetaDict]
