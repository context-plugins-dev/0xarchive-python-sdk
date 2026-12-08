from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MaBreadthCounts(SdkBaseModel):
    """The counts a moving-average breadth reading is made from. ``above + at + below = eligible``; ``eligible +
    excluded_stale_price + excluded_short_history = candidates``."""

    candidates: int
    """Every perp the venue has listed, from its first one-minute candle on, delisted perps included."""

    eligible: int
    """Candidates with a recent price and n days of history: the denominator of ``value_pct``."""

    above: int
    """Eligible perps whose price is above their n-day moving average."""

    at: int
    """Eligible perps whose price equals their n-day moving average."""

    below: int
    """Eligible perps whose price is below their n-day moving average."""

    excluded_stale_price: int
    """Candidates with no one-minute close in the 24 hours before the reading. A delisted perp is counted here from 24
    hours after its last trade."""

    excluded_short_history: int
    """Candidates younger than n UTC days before the reading's day."""


class MaBreadthCountsDict(TypedDict):
    candidates: int
    eligible: int
    above: int
    at: int
    below: int
    excluded_stale_price: int
    excluded_short_history: int
