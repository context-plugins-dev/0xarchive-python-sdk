from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .position_change import PositionChange, PositionChangeDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponsePositionChangeArray(SdkBaseModel):
    """Position change log legs in timestamp order."""

    success: bool
    data: list[PositionChange]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponsePositionChangeArrayDict(TypedDict):
    success: bool
    data: list[PositionChangeDict]
    meta: PositionsMetaDict
