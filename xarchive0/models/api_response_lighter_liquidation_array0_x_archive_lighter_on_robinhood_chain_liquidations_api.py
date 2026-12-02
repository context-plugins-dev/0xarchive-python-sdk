from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lighter_liquidation0_x_archive_lighter_on_robinhood_chain_liquidations_api import (
    LighterLiquidation0XArchiveLighterOnRobinhoodChainLiquidationsApi,
    LighterLiquidation0XArchiveLighterOnRobinhoodChainLiquidationsApiDict,
)
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi(SdkBaseModel):
    """API response containing an array of native Lighter liquidation events"""

    success: Optional[bool] = UNSET
    data: Optional[list[LighterLiquidation0XArchiveLighterOnRobinhoodChainLiquidationsApi]] = UNSET
    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[LighterLiquidation0XArchiveLighterOnRobinhoodChainLiquidationsApiDict]]
    meta: NotRequired[ResponseMetaDict]
