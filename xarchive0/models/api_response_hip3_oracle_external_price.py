from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hip3_oracle_external_price import Hip3OracleExternalPrice, Hip3OracleExternalPriceDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseHip3OracleExternalPrice(SdkBaseModel):
    """API response containing HIP-3 oracle external price data."""

    success: Optional[bool] = UNSET
    data: Optional[Hip3OracleExternalPrice] = UNSET
    """Latest deployer-pushed external and mark price for a HIP-3 market."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseHip3OracleExternalPriceDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3OracleExternalPriceDict]
    meta: NotRequired[ResponseMetaDict]
