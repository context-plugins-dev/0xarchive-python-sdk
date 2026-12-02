from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip3_oracle_external_price import Hip3OracleExternalPrice, Hip3OracleExternalPriceDict


class ApiResponseHip3OracleExternalPrice(SdkBaseModel):
    """API response containing HIP-3 oracle external price data."""

    success: Optional[bool] = UNSET
    data: Optional[Hip3OracleExternalPrice] = UNSET
    """Latest deployer-pushed external and mark price for a HIP-3 market."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip3OracleExternalPriceDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3OracleExternalPriceDict]
    meta: NotRequired[ApiMetaDict]
