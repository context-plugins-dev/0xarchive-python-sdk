from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.source import SourceOrStr
from .enums.venue import VenueOrStr
from .market_positions_summary import MarketPositionsSummary, MarketPositionsSummaryDict


class PositionsMeta(SdkBaseModel):
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""

    count: int
    """Number of records returned."""

    next_cursor: OptionalNullable[str] = UNSET
    """Signed, opaque cursor for the next page, bound to the request; present exactly when ``has_more`` is ``true``.
    Pass it back with the same parameters. A market cursor pins its snapshot; if that snapshot is replaced or expires
    the next page answers 409 ``snapshot_advanced``."""

    request_id: UUID
    """Unique request ID for support."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """Instant the returned state describes: the snapshot tick or hour, or the requested as-of time."""

    snapshot_ts: Optional[RFC3339DateTime] = UNSET
    """Committed snapshot the response was read from. Market routes echo the resolved ``hour`` here."""

    source: Optional[SourceOrStr] = UNSET
    """How the rows were produced: ``snapshot`` (live or hourly snapshot), ``reconstructed`` (as-of state between
    snapshots), or ``changes`` (change log), or ``funding`` (wallet funding payments)."""

    quality: Optional[str] = UNSET
    """Completeness of the snapshot the response was read from: ``complete``, ``partial``, or ``degraded``. Rows carry
    their own ``quality``. On Lighter and Robinhood Chain, snapshots from the latest day, before the venue's daily trade
    reconcile, can read ``degraded`` while their rows read ``preliminary``; they read ``complete`` once the reconcile
    has run."""

    stale: Optional[bool] = UNSET
    """True on current reads when the latest snapshot is older than 12 minutes; paired with ``notice``."""

    built_through: Optional[RFC3339DateTime] = UNSET
    """Every event before this instant is built into the change log and as-of state. Reads are clamped to it."""

    finalized_through: Optional[RFC3339DateTime] = UNSET
    """Every event before this instant is final and will not be re-derived (Lighter: the trade finalization watermark).
    Never later than ``built_through``."""

    requested_end: Optional[RFC3339DateTime] = UNSET
    """The ``end`` or ``timestamp`` the caller asked for, echoed when the read was clamped."""

    clamped_to: Optional[RFC3339DateTime] = UNSET
    """Boundary the read was clamped to (``built_through``). Present only when clamped."""

    totals: Optional[MarketPositionsSummary] = UNSET
    """Market listings, first page only: aggregates over the whole filtered result set, not just this page."""

    coverage_from: Optional[RFC3339DateTime] = UNSET
    """Coverage start, present with ``notice`` when the request falls before coverage or the address has no recorded
    activity."""

    notice: Optional[str] = UNSET
    """Human-readable advisory: before coverage, no recorded activity, or a stale snapshot."""

    has_more: Optional[bool] = UNSET
    """Cursor-paged routes: whether another page follows. ``next_cursor`` is present exactly when this is ``true``. A
    final page can be empty when the previous page was exactly full; ``has_more`` is ``false`` on it."""

    symbol: Optional[str] = UNSET
    """Per-symbol routes: the canonical public symbol the response describes (for example ``BTC``, ``xyz:TSLA``,
    ``HYPE-USDC``, ``#0``)."""

    venue: Optional[VenueOrStr] = UNSET
    """Per-symbol routes: the venue the response describes."""


class PositionsMetaDict(TypedDict):
    count: int
    next_cursor: NotRequired[str | None]
    request_id: UUID
    as_of: NotRequired[RFC3339DateTime]
    snapshot_ts: NotRequired[RFC3339DateTime]
    source: NotRequired[SourceOrStr]
    quality: NotRequired[str]
    stale: NotRequired[bool]
    built_through: NotRequired[RFC3339DateTime]
    finalized_through: NotRequired[RFC3339DateTime]
    requested_end: NotRequired[RFC3339DateTime]
    clamped_to: NotRequired[RFC3339DateTime]
    totals: NotRequired[MarketPositionsSummaryDict]
    coverage_from: NotRequired[RFC3339DateTime]
    notice: NotRequired[str]
    has_more: NotRequired[bool]
    symbol: NotRequired[str]
    venue: NotRequired[VenueOrStr]
