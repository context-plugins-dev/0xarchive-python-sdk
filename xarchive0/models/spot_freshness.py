from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .spot_freshness_bucket import SpotFreshnessBucket, SpotFreshnessBucketDict


class SpotFreshness(SdkBaseModel):
    """Freshness state for a Hyperliquid Spot pair."""

    symbol: str
    coin: str
    exchange: str
    measured_at: RFC3339DateTime
    orderbook: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""

    trades: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""

    l4_checkpoints: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""

    l4_diffs: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""

    orders: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""

    twap: Optional[SpotFreshnessBucket] = UNSET
    """Freshness state for one Hyperliquid Spot data type."""


class SpotFreshnessDict(TypedDict):
    symbol: str
    coin: str
    exchange: str
    measured_at: RFC3339DateTime
    orderbook: NotRequired[SpotFreshnessBucketDict]
    trades: NotRequired[SpotFreshnessBucketDict]
    l4_checkpoints: NotRequired[SpotFreshnessBucketDict]
    l4_diffs: NotRequired[SpotFreshnessBucketDict]
    orders: NotRequired[SpotFreshnessBucketDict]
    twap: NotRequired[SpotFreshnessBucketDict]
