from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip3_oracle_discovery_bounds import Hip3OracleDiscoveryBounds, Hip3OracleDiscoveryBoundsDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip3OracleDiscoveryBounds(SdkBaseModel):
    """API response containing HIP-3 oracle discovery bounds."""

    success: Optional[bool] = UNSET
    data: Optional[Hip3OracleDiscoveryBounds] = UNSET
    """Instantaneous HIP-3 discovery bounds derived from the current reference price and max leverage."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip3OracleDiscoveryBoundsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3OracleDiscoveryBoundsDict]
    meta: NotRequired[ResponseMetaDict]
