from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_summary import AccountSummary, AccountSummaryDict
from .enums.account_seen import AccountSeenOrStr
from .position import Position, PositionDict


class WalletPositions(SdkBaseModel):
    """Positions of one wallet or account at one instant."""

    positions: list[Position]
    account: AccountSummary
    """Account summary on the first page of a snapshot read. Hyperliquid core: the wallet's summary when the snapshot
    holds one. HIP-3: when the request is scoped to one dex. Lighter: position aggregates when no ``symbol`` filter is
    set. Null otherwise, on later pages, and on as-of reconstructions."""

    account_seen: Optional[AccountSeenOrStr] = UNSET
    """Present only when ``positions`` is empty: ``flat`` (activity is recorded but no position is open), ``never_seen``
    (no recorded activity in the covered history, with ``meta.notice`` and ``meta.coverage_from``), or
    ``outside_coverage`` (the requested instant is before coverage)."""


class WalletPositionsDict(TypedDict):
    positions: list[PositionDict]
    account: AccountSummaryDict
    account_seen: NotRequired[AccountSeenOrStr]
