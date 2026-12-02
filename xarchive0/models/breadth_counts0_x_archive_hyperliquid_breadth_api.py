from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BreadthCounts0XArchiveHyperliquidBreadthApi(SdkBaseModel):
    """Auditable counts behind an aggregate Hyperliquid core perpetual or HIP-3 breadth snapshot."""

    candidates: int
    """Cumulative candidate instruments considered at this calculation cutoff. This is not a fixed inventory, and
    candidate counts are not guaranteed to be monotonic across historical snapshots."""

    eligible: int
    """Eligible instruments included in the headline percentage."""

    above: int
    """Eligible instruments trading above their current UTC-session VWAP."""

    at: int
    """Eligible instruments at their current UTC-session VWAP."""

    below: int
    """Eligible instruments trading below their current UTC-session VWAP."""

    excluded_no_session_volume: int
    """Candidates excluded because the current UTC session has no qualifying volume."""

    excluded_stale_price: int
    """Candidates with session volume excluded because their most recent completed 1-minute candle close was older than
    the 5-minute freshness threshold at the calculation cutoff. Candidates without session volume are counted only in
    excluded_no_session_volume."""


class BreadthCounts0XArchiveHyperliquidBreadthApiDict(TypedDict):
    candidates: int
    eligible: int
    above: int
    at: int
    below: int
    excluded_no_session_volume: int
    excluded_stale_price: int
