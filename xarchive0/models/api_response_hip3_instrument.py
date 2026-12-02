from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip3_instrument import Hip3Instrument, Hip3InstrumentDict


class ApiResponseHip3Instrument(SdkBaseModel):
    """API response wrapping a single HIP-3 instrument"""

    success: Optional[bool] = UNSET
    data: Optional[Hip3Instrument] = UNSET
    """HIP-3 Builder Perps instrument with latest market data. Derived from live open interest data."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip3InstrumentDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip3InstrumentDict]
    meta: NotRequired[ApiMetaDict]
