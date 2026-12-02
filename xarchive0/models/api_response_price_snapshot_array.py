from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .price_snapshot import PriceSnapshot, PriceSnapshotDict


class ApiResponsePriceSnapshotArray(SdkBaseModel):
    """API response containing an array of price snapshots"""

    success: Optional[bool] = UNSET
    data: Optional[list[PriceSnapshot]] = UNSET
    meta: Optional[Meta] = UNSET


class ApiResponsePriceSnapshotArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[PriceSnapshotDict]]
    meta: NotRequired[MetaDict]
