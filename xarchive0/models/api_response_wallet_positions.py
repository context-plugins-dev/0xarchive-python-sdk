from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .positions_meta import PositionsMeta, PositionsMetaDict
from .wallet_positions import WalletPositions, WalletPositionsDict


class ApiResponseWalletPositions(SdkBaseModel):
    """Positions of one wallet or account."""

    success: bool
    data: WalletPositions
    """Positions of one wallet or account at one instant."""

    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseWalletPositionsDict(TypedDict):
    success: bool
    data: WalletPositionsDict
    meta: PositionsMetaDict
