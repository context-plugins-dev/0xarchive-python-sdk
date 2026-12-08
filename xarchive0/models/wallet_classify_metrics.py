from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WalletClassifyMetrics(SdkBaseModel):
    """Precomputed wallet behavior metrics."""

    model_config = ConfigDict(extra="forbid")

    total_orders: Optional[int] = UNSET
    cancel_rate: Optional[float] = UNSET
    fill_rate: Optional[float] = UNSET
    order_to_trade_ratio: Optional[float] = UNSET
    ioc_ratio: Optional[float] = UNSET
    post_only_ratio: Optional[float] = UNSET
    tpsl_ratio: Optional[float] = UNSET
    trigger_order_ratio: Optional[float] = UNSET
    unique_coins_traded: Optional[int] = UNSET
    uses_tpsl: Optional[bool] = UNSET
    uses_builder: Optional[bool] = UNSET
    top_builder: Optional[str] = UNSET
    """Builder address this wallet routed the most orders through. Omitted when the wallet used no builder."""

    avg_order_size_usd: Optional[float] = UNSET
    max_order_size_usd: Optional[float] = UNSET
    median_cancel_speed_ms: Optional[float] = UNSET
    active_hours: Optional[int] = UNSET
    total_fills: Optional[int] = UNSET
    total_volume_usd: Optional[float] = UNSET
    maker_ratio: Optional[float] = UNSET
    long_short_ratio: Optional[float] = UNSET
    buy_volume_usd: Optional[float] = UNSET
    sell_volume_usd: Optional[float] = UNSET
    total_fees_usd: Optional[float] = UNSET
    realized_pnl_usd: Optional[float] = UNSET
    liquidation_count: Optional[int] = UNSET
    max_single_fill_usd: Optional[float] = UNSET
    unique_fill_coins: Optional[int] = UNSET
    uses_twap: Optional[bool] = UNSET
    twap_fill_ratio: Optional[float] = UNSET
    uses_cloid: Optional[bool] = UNSET
    cloid_ratio: Optional[float] = UNSET
    uses_priority_gas: Optional[bool] = UNSET
    total_priority_gas_paid: Optional[float] = UNSET
    total_builder_fees_paid: Optional[float] = UNSET


class WalletClassifyMetricsDict(TypedDict):
    total_orders: NotRequired[int]
    cancel_rate: NotRequired[float]
    fill_rate: NotRequired[float]
    order_to_trade_ratio: NotRequired[float]
    ioc_ratio: NotRequired[float]
    post_only_ratio: NotRequired[float]
    tpsl_ratio: NotRequired[float]
    trigger_order_ratio: NotRequired[float]
    unique_coins_traded: NotRequired[int]
    uses_tpsl: NotRequired[bool]
    uses_builder: NotRequired[bool]
    top_builder: NotRequired[str]
    avg_order_size_usd: NotRequired[float]
    max_order_size_usd: NotRequired[float]
    median_cancel_speed_ms: NotRequired[float]
    active_hours: NotRequired[int]
    total_fills: NotRequired[int]
    total_volume_usd: NotRequired[float]
    maker_ratio: NotRequired[float]
    long_short_ratio: NotRequired[float]
    buy_volume_usd: NotRequired[float]
    sell_volume_usd: NotRequired[float]
    total_fees_usd: NotRequired[float]
    realized_pnl_usd: NotRequired[float]
    liquidation_count: NotRequired[int]
    max_single_fill_usd: NotRequired[float]
    unique_fill_coins: NotRequired[int]
    uses_twap: NotRequired[bool]
    twap_fill_ratio: NotRequired[float]
    uses_cloid: NotRequired[bool]
    cloid_ratio: NotRequired[float]
    uses_priority_gas: NotRequired[bool]
    total_priority_gas_paid: NotRequired[float]
    total_builder_fees_paid: NotRequired[float]
