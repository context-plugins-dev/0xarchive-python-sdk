from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.side0_xarchive_hip3_builder_perps_positions_api import Side0XarchiveHip3BuilderPerpsPositionsApiOrStr


class MarketPosition(SdkBaseModel):
    """One open position in a market-wide listing (``/positions/{symbol}`` and bulk ``/positions``). A lean record: use
    the wallet or account routes for the full ``Position``."""

    snapshot_ts: Optional[RFC3339DateTime] = UNSET
    """Hour the row describes. Present on bulk ``/positions`` rows."""

    user_address: Optional[str] = UNSET
    """Hyperliquid and HIP-3 only: wallet address holding the position (lowercase)."""

    account_index: Optional[str] = UNSET
    """Lighter only: account index as a string."""

    account_kind: Optional[str] = UNSET
    """Lighter only: ``user``, ``insurance``, ``settlement``, or ``system``."""

    symbol: str
    """Market symbol (HIP-3: ``dex:COIN``)."""

    coin: str
    """Alias of ``symbol``."""

    dex: Optional[str] = UNSET
    """HIP-3 only: dex of the market."""

    size: str
    """Signed position size in base units."""

    side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr
    entry_price: str | None
    """Average entry price."""

    mark_price: str | None
    """Mark price."""

    position_value: str | None
    """Absolute position value in USD. Listings sort by this value, largest first."""

    unrealized_pnl: str | None
    """Unrealized PnL in USD."""

    leverage_type: str
    """``cross``, ``isolated``, or ``unknown`` (Lighter: the margin mode)."""

    liquidation_price: str | None
    """Reported liquidation price. Hyperliquid only; null on Lighter."""

    quality: str
    """Quality of this row. ``complete``, ``partial`` (a mark or entry is missing, so value and PnL fields are null; or,
    on Hyperliquid and HIP-3, the position opened after the clearinghouse snapshot the row was built from, so
    ``leverage_type`` is ``unknown`` and ``liquidation_price`` is null), or ``degraded``. Lighter rows can also read
    ``preliminary`` (built from real-time trades not yet reconciled), ``unreconciled`` (a market with no reconciled
    trades), or ``incomplete``. No row reads ``complete`` when its own data is not complete, or when its snapshot has a
    problem that could not be pinned to specific rows. A small number of Hyperliquid positions around three short
    windows in June and July 2025, where Hyperliquid's published fill data has gaps, read ``partial``."""


class MarketPositionDict(TypedDict):
    snapshot_ts: NotRequired[RFC3339DateTime]
    user_address: NotRequired[str]
    account_index: NotRequired[str]
    account_kind: NotRequired[str]
    symbol: str
    coin: str
    dex: NotRequired[str]
    size: str
    side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr
    entry_price: str | None
    mark_price: str | None
    position_value: str | None
    unrealized_pnl: str | None
    leverage_type: str
    liquidation_price: str | None
    quality: str
