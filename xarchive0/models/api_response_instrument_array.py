from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .instrument import Instrument, InstrumentDict


class ApiResponseInstrumentArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[Instrument]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseInstrumentArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[InstrumentDict]]
    meta: NotRequired[ApiMetaDict]
