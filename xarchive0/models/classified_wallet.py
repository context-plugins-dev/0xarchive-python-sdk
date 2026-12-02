from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .wallet_classify_metrics import WalletClassifyMetrics, WalletClassifyMetricsDict


class ClassifiedWallet(SdkBaseModel):
    """Wallet plus its precomputed behavior metrics."""

    address: str
    """Wallet address."""

    metrics: WalletClassifyMetrics
    """Precomputed wallet behavior metrics."""

    period: str
    """Metric lookback period."""


class ClassifiedWalletDict(TypedDict):
    address: str
    metrics: WalletClassifyMetricsDict
    period: str
