from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trigger_levels_data import TriggerLevelsData, TriggerLevelsDataDict


class ApiResponseTriggerLevels(SdkBaseModel):
    """API response containing the pending trigger-order map."""

    success: Optional[bool] = UNSET
    data: Optional[TriggerLevelsData] = UNSET
    """Currently pending stop-loss and take-profit trigger orders grouped into price buckets around the current mid/mark
    price. Voluntary trigger orders, not projected forced liquidations."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseTriggerLevelsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[TriggerLevelsDataDict]
    meta: NotRequired[ResponseMetaDict]
