from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .breadth_counts0_x_archive_hyperliquid_breadth_api import (
    BreadthCounts0XArchiveHyperliquidBreadthApi,
    BreadthCounts0XArchiveHyperliquidBreadthApiDict,
)
from .breadth_namespace_counts0_x_archive_hyperliquid_breadth_api import (
    BreadthNamespaceCounts0XArchiveHyperliquidBreadthApi,
    BreadthNamespaceCounts0XArchiveHyperliquidBreadthApiDict,
)


class BreadthSnapshot0XArchiveHyperliquidBreadthApi(SdkBaseModel):
    """Aggregate percentage of eligible Hyperliquid core perpetual or HIP-3 instruments trading above their current
    UTC-session VWAP. The same validated snapshot shape is used for both families; per-symbol VWAPs are not served."""

    session_date: Date
    """UTC session date."""

    calculated_at: RFC3339DateTime
    """UTC calculation cutoff for this validated snapshot. It identifies the cutoff used for included candle data and is
    not a source-freshness guarantee."""

    value_pct: float | None
    """100 times above divided by eligible; null when eligible is zero and never interpret null as 0%."""

    coverage_ratio: float
    """Eligible divided by candidates, constrained to the range 0..1."""

    counts: BreadthCounts0XArchiveHyperliquidBreadthApi
    """Auditable counts behind an aggregate Hyperliquid core perpetual or HIP-3 breadth snapshot."""

    namespaces: BreadthNamespaceCounts0XArchiveHyperliquidBreadthApi
    """Per-namespace count breakdowns for the shared core and HIP-3 breadth shape. Core perpetual responses always
    return empty maps. HIP-3 responses use builder namespace keys where counts are nonzero, so an individual map may be
    empty."""


class BreadthSnapshot0XArchiveHyperliquidBreadthApiDict(TypedDict):
    session_date: Date
    calculated_at: RFC3339DateTime
    value_pct: float | None
    coverage_ratio: float
    counts: BreadthCounts0XArchiveHyperliquidBreadthApiDict
    namespaces: BreadthNamespaceCounts0XArchiveHyperliquidBreadthApiDict
