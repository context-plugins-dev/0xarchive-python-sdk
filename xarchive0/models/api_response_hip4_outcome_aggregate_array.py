from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_outcome_aggregate import Hip4OutcomeAggregate, Hip4OutcomeAggregateDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4OutcomeAggregateArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 outcome aggregates (without ``aggregated_oi``; use
    ``/outcomes/{outcome_id}`` for the detail variant)"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4OutcomeAggregate]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OutcomeAggregateArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OutcomeAggregateDict]]
    meta: NotRequired[ResponseMetaDict]
