from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_positions_summary import MarketPositionsSummary, MarketPositionsSummaryDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponseMarketPositionsSummaryArray(SdkBaseModel):
    """Market long/short aggregates: one point now, or one per hour."""

    success: bool
    data: list[MarketPositionsSummary]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseMarketPositionsSummaryArrayDict(TypedDict):
    success: bool
    data: list[MarketPositionsSummaryDict]
    meta: PositionsMetaDict
