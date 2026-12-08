from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_open_interest_record import Hip4OpenInterestRecord, Hip4OpenInterestRecordDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4OpenInterestArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 per-side open-interest records"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4OpenInterestRecord]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OpenInterestArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OpenInterestRecordDict]]
    meta: NotRequired[ResponseMetaDict]
