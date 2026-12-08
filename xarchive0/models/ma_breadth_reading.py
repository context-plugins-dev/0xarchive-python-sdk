from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.n import NOrInt
from .ma_breadth_counts import MaBreadthCounts, MaBreadthCountsDict
from .ma_breadth_distance import MaBreadthDistance, MaBreadthDistanceDict


class MaBreadthReading(SdkBaseModel):
    """One moving-average breadth reading: the last reading of a bucket."""

    timestamp: RFC3339DateTime
    """Bucket open time, RFC 3339 UTC."""

    timestamp_ms: int
    """``timestamp`` as Unix milliseconds."""

    calculated_at: RFC3339DateTime
    """The reading's instant: the bucket's end, or for the bucket still forming the newest settled minute, about 4
    minutes before now."""

    calculated_at_ms: int
    """``calculated_at`` as Unix milliseconds."""

    n: NOrInt
    """The moving average's length in days."""

    method: str
    """Version of the method: ``ma-breadth/1``."""

    value_pct: float | None
    """100 * above / eligible, to 4 decimals. Null when nothing is eligible, never 0."""

    coverage_ratio: float
    """eligible / candidates, to 4 decimals. It depends on n and falls as perps delist: it is not a data-quality measure
    and is not comparable with breadth above session VWAP."""

    counts: MaBreadthCounts
    """The counts a moving-average breadth reading is made from. ``above + at + below = eligible``; ``eligible +
    excluded_stale_price + excluded_short_history = candidates``."""

    distance: MaBreadthDistance
    """Quartiles of price / average - 1 over the eligible perps, to 6 decimals, linear interpolation. Each is null when
    nothing is eligible, never 0."""

    is_final: bool
    """Every candle the reading uses is final. A final reading changes only if the candles it uses are rebuilt."""


class MaBreadthReadingDict(TypedDict):
    timestamp: RFC3339DateTime
    timestamp_ms: int
    calculated_at: RFC3339DateTime
    calculated_at_ms: int
    n: NOrInt
    method: str
    value_pct: float | None
    coverage_ratio: float
    counts: MaBreadthCountsDict
    distance: MaBreadthDistanceDict
    is_final: bool
