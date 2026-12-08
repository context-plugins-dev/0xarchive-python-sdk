from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_outcome import Hip4Outcome, Hip4OutcomeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4OutcomeArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 per-side instruments"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4Outcome]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OutcomeArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OutcomeDict]]
    meta: NotRequired[ResponseMetaDict]
