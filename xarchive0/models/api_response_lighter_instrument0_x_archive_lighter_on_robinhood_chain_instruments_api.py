from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_instrument import LighterInstrument, LighterInstrumentDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[LighterInstrument] = UNSET
    """Trading instrument specification (Lighter). Different schema from Hyperliquid Instrument."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[LighterInstrumentDict]
    meta: NotRequired[ResponseMetaDict]
