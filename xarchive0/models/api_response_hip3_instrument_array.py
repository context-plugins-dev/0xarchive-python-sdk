from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip3_instrument import Hip3Instrument, Hip3InstrumentDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip3InstrumentArray(SdkBaseModel):
    """API response wrapping an array of HIP-3 instruments"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip3Instrument]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip3InstrumentArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip3InstrumentDict]]
    meta: NotRequired[ResponseMetaDict]
