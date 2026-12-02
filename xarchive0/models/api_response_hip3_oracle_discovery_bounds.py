from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip3_oracle_discovery_bounds import Hip3OracleDiscoveryBounds, Hip3OracleDiscoveryBoundsDict


class ApiResponseHip3OracleDiscoveryBounds(SdkBaseModel):
    """API response containing HIP-3 oracle discovery bounds."""

    success: Optional[bool] = UNSET
    data: Optional[Hip3OracleDiscoveryBounds] = UNSET
    """Instantaneous HIP-3 discovery bounds derived from the current reference price and max leverage."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip3OracleDiscoveryBoundsDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3OracleDiscoveryBoundsDict]
    meta: NotRequired[ApiMetaDict]
