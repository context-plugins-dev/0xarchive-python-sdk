from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .breadth_snapshot import BreadthSnapshot, BreadthSnapshotDict


class ApiResponseBreadthSnapshotArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[BreadthSnapshot]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseBreadthSnapshotArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[BreadthSnapshotDict]]
    meta: NotRequired[ApiMetaDict]
