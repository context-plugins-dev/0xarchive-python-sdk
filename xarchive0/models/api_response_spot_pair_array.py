from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .spot_pair import SpotPair, SpotPairDict


class ApiResponseSpotPairArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[SpotPair]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseSpotPairArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[SpotPairDict]]
    meta: NotRequired[ApiMetaDict]
