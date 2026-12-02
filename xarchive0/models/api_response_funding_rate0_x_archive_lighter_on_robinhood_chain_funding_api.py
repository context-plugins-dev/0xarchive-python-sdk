from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .funding_rate import FundingRate, FundingRateDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[FundingRate] = UNSET
    """Funding rate record"""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[FundingRateDict]
    meta: NotRequired[ResponseMetaDict]
