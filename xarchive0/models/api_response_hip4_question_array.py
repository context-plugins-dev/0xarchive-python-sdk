from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_question import Hip4Question, Hip4QuestionDict


class ApiResponseHip4QuestionArray(SdkBaseModel):
    """API response containing HIP-4 questions."""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4Question]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4QuestionArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4QuestionDict]]
    meta: NotRequired[ApiMetaDict]
