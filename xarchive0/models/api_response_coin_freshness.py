from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .coin_freshness import CoinFreshness, CoinFreshnessDict


class ApiResponseCoinFreshness(SdkBaseModel):
    """API response wrapping coin freshness data"""

    success: Optional[bool] = UNSET
    data: Optional[CoinFreshness] = UNSET
    """Shared route-family freshness shape. Unsupported data-type buckets may be omitted; consult the operation
    description for each family."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseCoinFreshnessDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[CoinFreshnessDict]
    meta: NotRequired[ApiMetaDict]
