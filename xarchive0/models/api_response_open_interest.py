from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .open_interest import OpenInterest, OpenInterestDict


class ApiResponseOpenInterest(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[OpenInterest] = UNSET
    """Open interest snapshot with market context"""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseOpenInterestDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[OpenInterestDict]
    meta: NotRequired[ApiMetaDict]
