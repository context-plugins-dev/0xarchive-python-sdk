from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_outcome import Hip4Outcome, Hip4OutcomeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4Outcome(SdkBaseModel):
    """API response wrapping a single HIP-4 per-side instrument"""

    success: Optional[bool] = UNSET
    data: Optional[Hip4Outcome] = UNSET
    """HIP-4 per-side instrument metadata. One row per ``#N`` coin. Each outcome has two sides: side 0 (Yes) and side 1
    (No). Public asset_id formula: ``100_000_000 + 10*outcome_id + side``. Coin format: ``#<10*outcome_id + side>``."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OutcomeDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4OutcomeDict]
    meta: NotRequired[ResponseMetaDict]
