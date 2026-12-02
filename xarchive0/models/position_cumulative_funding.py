from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PositionCumulativeFunding(SdkBaseModel):
    """Cumulative funding in USD (decimal strings). Null when not reported, including every Lighter row and as-of
    reconstructions."""

    all_time: str | None
    """Funding paid or received over the account lifetime for this coin."""

    since_open: str | None
    """Funding since the current position opened."""

    since_change: str | None
    """Funding since the last change in position size."""


class PositionCumulativeFundingDict(TypedDict):
    all_time: str | None
    since_open: str | None
    since_change: str | None
