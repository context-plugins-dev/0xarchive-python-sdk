from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trigger_levels_history_item import TriggerLevelsHistoryItem, TriggerLevelsHistoryItemDict


class ApiResponseTriggerLevelsHistory(SdkBaseModel):
    """Paginated historical trigger-levels snapshots, ascending by snapshot_ts. When a page is full, meta.next_cursor
    carries the cursor for the next page."""

    success: Optional[bool] = UNSET
    data: Optional[list[TriggerLevelsHistoryItem]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseTriggerLevelsHistoryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[TriggerLevelsHistoryItemDict]]
    meta: NotRequired[ResponseMetaDict]
