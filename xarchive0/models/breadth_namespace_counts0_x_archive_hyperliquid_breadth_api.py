from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BreadthNamespaceCounts0XArchiveHyperliquidBreadthApi(SdkBaseModel):
    """Per-namespace count breakdowns for the shared core and HIP-3 breadth shape. Core perpetual responses always
    return empty maps. HIP-3 responses use builder namespace keys where counts are nonzero, so an individual map may be
    empty."""

    eligible: dict[str, int]
    """Eligible instrument counts by builder namespace for HIP-3; always empty for core perpetuals."""

    above: dict[str, int]
    """Above-VWAP instrument counts by builder namespace for HIP-3; always empty for core perpetuals."""

    at: dict[str, int]
    """At-VWAP instrument counts by builder namespace for HIP-3; always empty for core perpetuals."""

    below: dict[str, int]
    """Below-VWAP instrument counts by builder namespace for HIP-3; always empty for core perpetuals."""


class BreadthNamespaceCounts0XArchiveHyperliquidBreadthApiDict(TypedDict):
    eligible: dict[str, int]
    above: dict[str, int]
    at: dict[str, int]
    below: dict[str, int]
