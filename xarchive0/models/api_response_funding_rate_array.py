from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .funding_rate import FundingRate, FundingRateDict


class ApiResponseFundingRateArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[FundingRate]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseFundingRateArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[FundingRateDict]]
    meta: NotRequired[ApiMetaDict]
