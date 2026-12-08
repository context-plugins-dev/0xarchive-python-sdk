from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wallet_profile_metrics import WalletProfileMetrics, WalletProfileMetricsDict


class WalletProfile(SdkBaseModel):
    address: Optional[str] = UNSET
    """Wallet address, lowercase."""

    metrics: Optional[WalletProfileMetrics] = UNSET
    """Behavioral metrics for one wallet. Ratios run from 0 to 1 unless noted; USD values use fill or order price times
    size."""

    period: Optional[str] = UNSET
    """Lookback window that was applied, for example ``24h``."""


class WalletProfileDict(TypedDict):
    address: NotRequired[str]
    metrics: NotRequired[WalletProfileMetricsDict]
    period: NotRequired[str]
