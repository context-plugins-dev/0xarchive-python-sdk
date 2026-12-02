from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_question import Hip4Question, Hip4QuestionDict


class ApiResponseHip4Question(SdkBaseModel):
    """API response containing one HIP-4 question."""

    success: Optional[bool] = UNSET
    data: Optional[Hip4Question] = UNSET
    """HIP-4 question: multi-choice resolver that groups N binary outcomes under one ballot. One named outcome per
    choice plus a fallback outcome that wins when no named choice resolves."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4QuestionDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4QuestionDict]
    meta: NotRequired[ApiMetaDict]
