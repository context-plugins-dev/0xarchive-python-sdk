from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip4_outcome_aggregate import Hip4OutcomeAggregate, Hip4OutcomeAggregateDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip4OutcomeAggregate(SdkBaseModel):
    """API response wrapping a single HIP-4 outcome aggregate (with ``aggregated_oi`` populated on the detail
    endpoint)"""

    success: Optional[bool] = UNSET
    data: Optional[Hip4OutcomeAggregate] = UNSET
    """Per-outcome aggregate (both sides combined). Returned by ``/outcomes`` (list, without ``aggregated_oi``) and
    ``/outcomes/{outcome_id}`` (detail, with ``aggregated_oi`` populated)."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip4OutcomeAggregateDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4OutcomeAggregateDict]
    meta: NotRequired[ResponseMetaDict]
