from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .trigger_levels_data import TriggerLevelsData, TriggerLevelsDataDict


class ApiResponseTriggerLevels(SdkBaseModel):
    """API response containing the pending trigger-order map."""

    success: Optional[bool] = UNSET
    data: Optional[TriggerLevelsData] = UNSET
    """Currently pending stop-loss and take-profit trigger orders grouped into price buckets around the current mid/mark
    price. Voluntary trigger orders, not projected forced liquidations."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseTriggerLevelsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[TriggerLevelsDataDict]
    meta: NotRequired[ApiMetaDict]
