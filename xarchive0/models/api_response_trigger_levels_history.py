from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .trigger_levels_history_item import TriggerLevelsHistoryItem, TriggerLevelsHistoryItemDict


class ApiResponseTriggerLevelsHistory(SdkBaseModel):
    """Paginated historical trigger-levels snapshots, ascending by snapshot_ts. When a page is full, meta.next_cursor
    carries the cursor for the next page."""

    success: Optional[bool] = UNSET
    data: Optional[list[TriggerLevelsHistoryItem]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseTriggerLevelsHistoryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[TriggerLevelsHistoryItemDict]]
    meta: NotRequired[ApiMetaDict]
