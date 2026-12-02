from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BreadthNamespaceCounts(SdkBaseModel):
    """Per-builder-namespace count breakdowns keyed by namespace."""

    eligible: dict[str, int]
    """Eligible instrument counts by builder namespace."""

    above: dict[str, int]
    """Above-VWAP counts by builder namespace."""

    at: dict[str, int]
    """At-VWAP counts by builder namespace."""

    below: dict[str, int]
    """Below-VWAP counts by builder namespace."""


class BreadthNamespaceCountsDict(TypedDict):
    eligible: dict[str, int]
    above: dict[str, int]
    at: dict[str, int]
    below: dict[str, int]
