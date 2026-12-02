from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LiquidationLevelBucket(SdkBaseModel):
    """One price bucket of projected forced-liquidation exposure."""

    price: float
    """Bucket center price."""

    long_notional: float
    """USD notional of long positions projected to liquidate in this bucket."""

    short_notional: float
    """USD notional of short positions projected to liquidate in this bucket."""

    long_count: int
    """Number of long positions in this bucket."""

    short_count: int
    """Number of short positions in this bucket."""


class LiquidationLevelBucketDict(TypedDict):
    price: float
    long_notional: float
    short_notional: float
    long_count: int
    short_count: int
