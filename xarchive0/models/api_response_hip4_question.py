from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_question import Hip4Question, Hip4QuestionDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4Question(SdkBaseModel):
    """API response containing one HIP-4 question."""

    success: Optional[bool] = UNSET
    data: Optional[Hip4Question] = UNSET
    """HIP-4 question: multi-choice resolver that groups N binary outcomes under one ballot. One named outcome per
    choice plus a fallback outcome that wins when no named choice resolves."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4QuestionDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4QuestionDict]
    meta: NotRequired[ResponseMetaDict]
