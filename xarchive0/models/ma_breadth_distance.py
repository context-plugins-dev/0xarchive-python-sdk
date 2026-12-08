from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MaBreadthDistance(SdkBaseModel):
    """Quartiles of price / average - 1 over the eligible perps, to 6 decimals, linear interpolation. Each is null when
    nothing is eligible, never 0."""

    p25: float | None
    median: float | None
    p75: float | None


class MaBreadthDistanceDict(TypedDict):
    p25: float | None
    median: float | None
    p75: float | None
