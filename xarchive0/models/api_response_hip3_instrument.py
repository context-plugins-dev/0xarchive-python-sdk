from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip3_instrument import Hip3Instrument, Hip3InstrumentDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip3Instrument(SdkBaseModel):
    """API response wrapping a single HIP-3 instrument"""

    success: Optional[bool] = UNSET
    data: Optional[Hip3Instrument] = UNSET
    """HIP-3 Builder Perps instrument with latest market data. Derived from live open interest data."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip3InstrumentDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3InstrumentDict]
    meta: NotRequired[ResponseMetaDict]
