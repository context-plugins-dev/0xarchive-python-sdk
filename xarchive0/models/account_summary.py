from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class AccountSummary(SdkBaseModel):
    """Account summary. Hyperliquid and HIP-3 carry the perp clearinghouse fields of one account (HIP-3: one per dex).
    Lighter carries position aggregates only (``account_index``, totals, and counts). A total is null when any position
    in it has no mark, never a partial sum."""

    snapshot_ts: Optional[RFC3339DateTime] = UNSET
    """Hour the row describes. Present on hourly history rows only."""

    account_index: Optional[str] = UNSET
    """Lighter only: account index as a string."""

    dex: Optional[str] = UNSET
    """HIP-3 only: dex the account summary belongs to."""

    account_value: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: account value in USD."""

    cross_account_value: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: cross-margin account value in USD."""

    collateral: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: collateral in USD."""

    total_margin_used: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: total margin used in USD."""

    cross_maintenance_margin_used: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: cross maintenance margin used in USD."""

    withdrawable: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: withdrawable amount in USD. Null outside the periods where it was captured."""

    total_position_value: str | None
    """Sum of absolute position values in USD."""

    total_unrealized_pnl: str | None
    """Sum of unrealized PnL in USD."""

    long_value: str | None
    """Value of long positions in USD."""

    short_value: str | None
    """Value of short positions in USD."""

    n_positions: int
    """Number of open positions."""

    account_mode: Optional[str] = UNSET
    """Hyperliquid and HIP-3 only: account abstraction mode, ``standard``, ``unified``, ``portfolio``,
    ``dex_abstraction``, or ``unknown``."""

    snapshot_as_of: OptionalNullable[RFC3339DateTime] = UNSET
    """Hyperliquid and HIP-3 only: time the clearinghouse fields describe."""

    quality: str
    """``complete``, ``partial`` (a total is null, or, on Hyperliquid and HIP-3, ``account_value`` and the other
    balances are null, as they are for an account that was not in the clearinghouse snapshot at ``snapshot_as_of``), or
    ``degraded``. Leverage does not affect it."""


class AccountSummaryDict(TypedDict):
    snapshot_ts: NotRequired[RFC3339DateTime]
    account_index: NotRequired[str]
    dex: NotRequired[str]
    account_value: NotRequired[str | None]
    cross_account_value: NotRequired[str | None]
    collateral: NotRequired[str | None]
    total_margin_used: NotRequired[str | None]
    cross_maintenance_margin_used: NotRequired[str | None]
    withdrawable: NotRequired[str | None]
    total_position_value: str | None
    total_unrealized_pnl: str | None
    long_value: str | None
    short_value: str | None
    n_positions: int
    account_mode: NotRequired[str]
    snapshot_as_of: NotRequired[RFC3339DateTime | None]
    quality: str
