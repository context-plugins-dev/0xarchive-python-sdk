from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .spot_pair import SpotPair, SpotPairDict


class ApiResponseSpotPair(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[SpotPair] = UNSET
    """Hyperliquid Spot pair metadata."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseSpotPairDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[SpotPairDict]
    meta: NotRequired[ApiMetaDict]
