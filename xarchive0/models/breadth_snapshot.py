from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .breadth_counts import BreadthCounts, BreadthCountsDict
from .breadth_namespace_counts import BreadthNamespaceCounts, BreadthNamespaceCountsDict


class BreadthSnapshot(SdkBaseModel):
    """Aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session VWAP. Per-symbol VWAPs
    are not served."""

    session_date: Date
    """UTC session date."""

    calculated_at: RFC3339DateTime
    """Timestamp when this snapshot was calculated."""

    value_pct: float | None
    """100 times above divided by eligible; null when eligible is zero."""

    coverage_ratio: float
    """Eligible divided by candidates, constrained to the range 0..1."""

    counts: BreadthCounts
    """Auditable counts behind an aggregate HIP-3 breadth snapshot."""

    namespaces: BreadthNamespaceCounts
    """Per-builder-namespace count breakdowns keyed by namespace."""


class BreadthSnapshotDict(TypedDict):
    session_date: Date
    calculated_at: RFC3339DateTime
    value_pct: float | None
    coverage_ratio: float
    counts: BreadthCountsDict
    namespaces: BreadthNamespaceCountsDict
