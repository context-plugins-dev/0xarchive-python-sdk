from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .lighter_instrument import LighterInstrument, LighterInstrumentDict


class ApiResponseLighterInstrumentArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[LighterInstrument]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseLighterInstrumentArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterInstrumentDict]]
    meta: NotRequired[ApiMetaDict]
