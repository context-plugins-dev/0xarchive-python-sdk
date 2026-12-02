from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .spot_freshness import SpotFreshness, SpotFreshnessDict


class ApiResponseSpotFreshness(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[SpotFreshness] = UNSET
    """Freshness state for a Hyperliquid Spot pair."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseSpotFreshnessDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[SpotFreshnessDict]
    meta: NotRequired[ApiMetaDict]
