from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .instrument import Instrument, InstrumentDict


class ApiResponseInstrument(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[Instrument] = UNSET
    """Trading instrument specification (Hyperliquid)"""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseInstrumentDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[InstrumentDict]
    meta: NotRequired[ApiMetaDict]
