from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .position import Position, PositionDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponsePositionArray(SdkBaseModel):
    """Hourly position rows."""

    success: bool
    data: list[Position]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponsePositionArrayDict(TypedDict):
    success: bool
    data: list[PositionDict]
    meta: PositionsMetaDict
