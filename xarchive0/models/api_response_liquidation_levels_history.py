from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .liquidation_levels_history_item import LiquidationLevelsHistoryItem, LiquidationLevelsHistoryItemDict


class ApiResponseLiquidationLevelsHistory(SdkBaseModel):
    """Paginated historical liquidation-levels snapshots, ascending by snapshot_ts. When a page is full,
    meta.next_cursor carries the cursor for the next page."""

    success: Optional[bool] = UNSET
    data: Optional[list[LiquidationLevelsHistoryItem]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseLiquidationLevelsHistoryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LiquidationLevelsHistoryItemDict]]
    meta: NotRequired[ApiMetaDict]
