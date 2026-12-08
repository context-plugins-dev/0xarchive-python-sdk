from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_open_interest_record import Hip4OpenInterestRecord, Hip4OpenInterestRecordDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4OpenInterest(SdkBaseModel):
    """API response wrapping a single HIP-4 per-side open-interest record"""

    success: Optional[bool] = UNSET
    data: Optional[Hip4OpenInterestRecord] = UNSET
    """HIP-4 per-side open-interest record. Mirrors the HIP-3 OI shape and adds ``outcome_id`` and ``side``.
    ``oracle_price`` is omitted for HIP-4 (outcomes have no oracle feed). Note: ``mark_price`` is an implied probability
    in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OpenInterestDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4OpenInterestRecordDict]
    meta: NotRequired[ResponseMetaDict]
