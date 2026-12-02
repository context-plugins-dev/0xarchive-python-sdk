from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .coin_summary import CoinSummary, CoinSummaryDict


class ApiResponseCoinSummary(SdkBaseModel):
    """API response wrapping a market summary"""

    success: Optional[bool] = UNSET
    data: Optional[CoinSummary] = UNSET
    """Shared market-summary shape. Route families omit unsupported optional fields; consult the operation description
    for family-specific applicability."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseCoinSummaryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[CoinSummaryDict]
    meta: NotRequired[ApiMetaDict]
