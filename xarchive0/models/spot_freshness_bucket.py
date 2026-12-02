from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class SpotFreshnessBucket(SdkBaseModel):
    """Freshness state for one Hyperliquid Spot data type."""

    lag_ms: OptionalNullable[int] = UNSET
    """Measured lag in milliseconds when available."""

    last_updated: OptionalNullable[RFC3339DateTime] = UNSET
    """Most recent update timestamp when available."""


class SpotFreshnessBucketDict(TypedDict):
    lag_ms: NotRequired[int | None]
    last_updated: NotRequired[RFC3339DateTime | None]
