from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_position import MarketPosition, MarketPositionDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponseMarketPositionArray(SdkBaseModel):
    """Open positions in a market or across markets."""

    success: bool
    data: list[MarketPosition]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseMarketPositionArrayDict(TypedDict):
    success: bool
    data: list[MarketPositionDict]
    meta: PositionsMetaDict
