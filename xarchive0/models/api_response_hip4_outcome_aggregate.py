from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_outcome_aggregate import Hip4OutcomeAggregate, Hip4OutcomeAggregateDict


class ApiResponseHip4OutcomeAggregate(SdkBaseModel):
    """API response wrapping a single HIP-4 outcome aggregate (with ``aggregated_oi`` populated on the detail
    endpoint)"""

    success: Optional[bool] = UNSET
    data: Optional[Hip4OutcomeAggregate] = UNSET
    """Per-outcome aggregate (both sides combined). Returned by ``/outcomes`` (list, without ``aggregated_oi``) and
    ``/outcomes/{outcome_id}`` (detail, with ``aggregated_oi`` populated)."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4OutcomeAggregateDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4OutcomeAggregateDict]
    meta: NotRequired[ApiMetaDict]
