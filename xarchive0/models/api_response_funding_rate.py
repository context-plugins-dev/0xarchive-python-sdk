from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .funding_rate import FundingRate, FundingRateDict


class ApiResponseFundingRate(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[FundingRate] = UNSET
    """Funding rate record"""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseFundingRateDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[FundingRateDict]
    meta: NotRequired[ApiMetaDict]
