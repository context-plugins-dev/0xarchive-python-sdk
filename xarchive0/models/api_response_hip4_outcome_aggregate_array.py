from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_outcome_aggregate import Hip4OutcomeAggregate, Hip4OutcomeAggregateDict


class ApiResponseHip4OutcomeAggregateArray(SdkBaseModel):
    """API response wrapping an array of HIP-4 outcome aggregates (without ``aggregated_oi``; use
    ``/outcomes/{outcome_id}`` for the detail variant)"""

    success: Optional[bool] = UNSET
    data: Optional[list[Hip4OutcomeAggregate]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4OutcomeAggregateArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[Hip4OutcomeAggregateDict]]
    meta: NotRequired[ApiMetaDict]
