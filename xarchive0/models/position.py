from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.side_position import SidePositionOrStr
from .position_cumulative_funding import PositionCumulativeFunding, PositionCumulativeFundingDict
from .position_leverage import PositionLeverage, PositionLeverageDict


class Position(SdkBaseModel):
    """One open position. Numbers are decimal strings (sizes to the market size precision, prices to the market price
    precision, USD values to 6 decimals); a flat position serializes as ``"0"``. Hyperliquid rows carry ``dex`` on
    HIP-3; Lighter rows carry ``account_index``, ``account_kind``, and the Lighter fields at the end. Fields a source
    does not report are null, never estimated."""

    snapshot_ts: Optional[RFC3339DateTime] = UNSET
    """Hour the row describes. Present on hourly history rows only."""

    account_index: Optional[str] = UNSET
    """Lighter only: account index, serialized as a string because it can exceed JavaScript integers."""

    account_kind: Optional[str] = UNSET
    """Lighter only: ``user``, ``insurance``, ``settlement``, or ``system``. Non-user accounts appear in market routes
    only with ``include_system=true``."""

    symbol: str
    """Market symbol (HIP-3: ``dex:COIN``)."""

    coin: str
    """Alias of ``symbol``."""

    dex: Optional[str] = UNSET
    """HIP-3 only: the dex the position belongs to."""

    size: str
    """Signed position size in base units (negative is short)."""

    side: SidePositionOrStr
    """Position side."""

    entry_price: str | None
    """Average entry price."""

    mark_price: str | None
    """Mark price used for value and PnL. Null when no mark is available."""

    mark_time: RFC3339DateTime | None
    """Time of the mark price."""

    position_value: str | None
    """Absolute position value in USD at the mark price."""

    unrealized_pnl: str | None
    """Unrealized PnL in USD at the mark price."""

    return_on_equity: str | None
    """Return on equity as a decimal ratio. Hyperliquid snapshot rows only."""

    leverage: PositionLeverage
    """Leverage of a position."""

    max_leverage: int | None
    """Maximum leverage allowed for the market. Hyperliquid snapshot rows only."""

    margin_used: str | None
    """Margin allocated to the position in USD. Hyperliquid snapshot rows only."""

    liquidation_price: str | None
    """Liquidation price as reported for the position. Hyperliquid snapshot rows only."""

    liquidation_price_status: str
    """How ``liquidation_price`` should be read: ``exact``, ``not_published_cross``, ``changed_since_snapshot``, or
    ``unavailable`` (always ``unavailable`` on Lighter and on as-of reconstructions)."""

    cum_funding: PositionCumulativeFunding
    """Cumulative funding in USD (decimal strings). Null when not reported, including every Lighter row and as-of
    reconstructions."""

    opened_at: RFC3339DateTime | None
    """Start of the current position lifecycle. Null when it opened before coverage."""

    snapshot_as_of: RFC3339DateTime | None
    """Time the leverage, margin, and funding fields describe, which can differ from the hour. Hyperliquid snapshot rows
    only."""

    quality: str
    """Quality of this row. ``complete``, ``partial`` (a mark or entry is missing, so value and PnL fields are null; or,
    on a Hyperliquid or HIP-3 snapshot, the position opened after ``snapshot_as_of``, so ``leverage.type`` is
    ``unknown`` and the leverage value, ``margin_used``, ``return_on_equity``, and liquidation price are null), or
    ``degraded``. Hyperliquid and HIP-3 reconstructions never carry leverage, so it does not affect their quality.
    Lighter rows can also read ``preliminary`` (built from real-time trades not yet reconciled), ``unreconciled`` (a
    market with no reconciled trades), or ``incomplete``. No row reads ``complete`` when its own data is not complete,
    or when its snapshot has a problem that could not be pinned to specific rows. A small number of Hyperliquid
    positions around three short windows in June and July 2025, where Hyperliquid's published fill data has gaps, read
    ``partial``."""

    initial_margin_fraction: OptionalNullable[str] = UNSET
    """Lighter only: initial margin fraction at the last trade, as a decimal ratio."""

    allocated_margin: OptionalNullable[str] = UNSET
    """Lighter only: isolated margin allocated to the position."""

    margin_mode: Optional[str] = UNSET
    """Lighter only: ``cross``, ``isolated``, or ``unknown``."""

    mark_source: Optional[str] = UNSET
    """Lighter only: where the mark came from: ``mark``, ``last_trade``, ``stale_mark``, or ``none``."""

    finalized: Optional[bool] = UNSET
    """Lighter only: true when every trade behind the row is final (reconciled)."""


class PositionDict(TypedDict):
    snapshot_ts: NotRequired[RFC3339DateTime]
    account_index: NotRequired[str]
    account_kind: NotRequired[str]
    symbol: str
    coin: str
    dex: NotRequired[str]
    size: str
    side: SidePositionOrStr
    entry_price: str | None
    mark_price: str | None
    mark_time: RFC3339DateTime | None
    position_value: str | None
    unrealized_pnl: str | None
    return_on_equity: str | None
    leverage: PositionLeverageDict
    max_leverage: int | None
    margin_used: str | None
    liquidation_price: str | None
    liquidation_price_status: str
    cum_funding: PositionCumulativeFundingDict
    opened_at: RFC3339DateTime | None
    snapshot_as_of: RFC3339DateTime | None
    quality: str
    initial_margin_fraction: NotRequired[str | None]
    allocated_margin: NotRequired[str | None]
    margin_mode: NotRequired[str]
    mark_source: NotRequired[str]
    finalized: NotRequired[bool]
