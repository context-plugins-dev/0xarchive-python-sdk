from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lighter_l1_account import LighterL1Account, LighterL1AccountDict


class LighterL1Accounts(SdkBaseModel):
    """Lighter mainnet accounts owned by one L1 address."""

    l1_address: str
    """L1 address, lowercase."""

    total_accounts: int
    """Number of accounts the address owns (across all pages)."""

    accounts: list[LighterL1Account]


class LighterL1AccountsDict(TypedDict):
    l1_address: str
    total_accounts: int
    accounts: list[LighterL1AccountDict]
