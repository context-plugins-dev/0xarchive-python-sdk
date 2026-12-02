from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .cvd_bucket import CvdBucket, CvdBucketDict


class ApiResponseCvdBucketArray(SdkBaseModel):
    """API response containing CVD buckets."""

    success: Optional[bool] = UNSET
    data: Optional[list[CvdBucket]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseCvdBucketArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[CvdBucketDict]]
    meta: NotRequired[ApiMetaDict]
