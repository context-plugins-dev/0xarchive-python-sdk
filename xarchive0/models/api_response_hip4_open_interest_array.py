from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_open_interest_record import Hip4OpenInterestRecord, Hip4OpenInterestRecordDict


class ApiResponseHip4OpenInterestArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 per-side open-interest records"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4OpenInterestRecord]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4OpenInterestArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OpenInterestRecordDict]]
    meta: NotRequired[ApiMetaDict]
