from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .open_interest import OpenInterest, OpenInterestDict


class ApiResponseOpenInterestArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[OpenInterest]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseOpenInterestArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[OpenInterestDict]]
    meta: NotRequired[ApiMetaDict]
