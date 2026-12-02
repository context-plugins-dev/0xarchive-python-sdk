from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .lighter_instrument import LighterInstrument, LighterInstrumentDict


class ApiResponseLighterInstrument(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[LighterInstrument] = UNSET
    """Trading instrument specification (Lighter). Different schema from Hyperliquid Instrument."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseLighterInstrumentDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[LighterInstrumentDict]
    meta: NotRequired[ApiMetaDict]
