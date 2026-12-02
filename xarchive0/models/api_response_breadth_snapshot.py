from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .breadth_snapshot import BreadthSnapshot, BreadthSnapshotDict


class ApiResponseBreadthSnapshot(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[BreadthSnapshot] = UNSET
    """Aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session VWAP. Per-symbol VWAPs
    are not served."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseBreadthSnapshotDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[BreadthSnapshotDict]
    meta: NotRequired[ApiMetaDict]
