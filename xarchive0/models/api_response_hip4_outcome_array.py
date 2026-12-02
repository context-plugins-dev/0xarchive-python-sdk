from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_outcome import Hip4Outcome, Hip4OutcomeDict


class ApiResponseHip4OutcomeArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 per-side instruments"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4Outcome]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4OutcomeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OutcomeDict]]
    meta: NotRequired[ApiMetaDict]
