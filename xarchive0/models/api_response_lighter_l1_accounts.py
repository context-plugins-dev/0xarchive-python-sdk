from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lighter_l1_accounts import LighterL1Accounts, LighterL1AccountsDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponseLighterL1Accounts(SdkBaseModel):
    """Lighter accounts owned by an L1 address."""

    success: bool
    data: LighterL1Accounts
    """Lighter mainnet accounts owned by one L1 address."""

    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseLighterL1AccountsDict(TypedDict):
    success: bool
    data: LighterL1AccountsDict
    meta: PositionsMetaDict
