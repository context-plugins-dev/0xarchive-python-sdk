from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MarketPositionsSummary(SdkBaseModel):
    """Long and short aggregates of every open position in one market at one snapshot. Averages cover only positions
    with a known entry (``*_positions_with_entry``). Shares are decimal ratios of the side or total value held by the
    ten largest positions."""

    snapshot_ts: RFC3339DateTime | None
    """Snapshot the aggregates describe."""

    symbol: str
    coin: str
    """Alias of ``symbol``."""

    dex: Optional[str] = UNSET
    """HIP-3 only."""

    long_count: int
    short_count: int
    long_size: str
    """Total long size in base units."""

    short_size: str
    """Total short size in base units."""

    long_value: str | None
    """Total long value in USD. Null when any long position has no mark."""

    short_value: str | None
    """Total short value in USD. Null when any short position has no mark."""

    long_avg_entry_price: str | None
    """Size-weighted average entry of long positions with a known entry."""

    short_avg_entry_price: str | None
    """Size-weighted average entry of short positions with a known entry."""

    long_positions_with_entry: int
    short_positions_with_entry: int
    long_top10_value_share: str | None
    """Share of long value held by the ten largest long positions."""

    short_top10_value_share: str | None
    """Share of short value held by the ten largest short positions."""

    top10_value_share: str | None
    """Share of total value held by the ten largest positions."""

    quality: str
    """``complete``, ``partial``, or ``degraded``, from this market's own rows. ``partial``: a position has no value, so
    the value totals and top-10 shares that include it are null, or, on Hyperliquid and HIP-3, a position has no entry
    price, so it is left out of the average entry price (``long_positions_with_entry`` and
    ``short_positions_with_entry`` count the positions each average covers). Leverage does not affect it."""


class MarketPositionsSummaryDict(TypedDict):
    snapshot_ts: RFC3339DateTime | None
    symbol: str
    coin: str
    dex: NotRequired[str]
    long_count: int
    short_count: int
    long_size: str
    short_size: str
    long_value: str | None
    short_value: str | None
    long_avg_entry_price: str | None
    short_avg_entry_price: str | None
    long_positions_with_entry: int
    short_positions_with_entry: int
    long_top10_value_share: str | None
    short_top10_value_share: str | None
    top10_value_share: str | None
    quality: str
