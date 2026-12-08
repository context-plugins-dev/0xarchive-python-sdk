from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WalletProfileMetrics(SdkBaseModel):
    """Behavioral metrics for one wallet. Ratios run from 0 to 1 unless noted; USD values use fill or order price times
    size."""

    total_orders: Optional[int] = UNSET
    """Orders placed."""

    cancel_rate: Optional[float] = UNSET
    """Share of orders canceled."""

    fill_rate: Optional[float] = UNSET
    """Share of orders filled."""

    order_to_trade_ratio: Optional[float] = UNSET
    """Orders placed per fill (0 when there are no fills)."""

    ioc_ratio: Optional[float] = UNSET
    """Share of orders that are immediate-or-cancel."""

    post_only_ratio: Optional[float] = UNSET
    """Share of orders that are post-only."""

    tpsl_ratio: Optional[float] = UNSET
    """Share of orders that are position TP/SL orders."""

    trigger_order_ratio: Optional[float] = UNSET
    """Share of orders that are trigger orders."""

    unique_coins_traded: Optional[int] = UNSET
    """Markets with orders."""

    uses_tpsl: Optional[bool] = UNSET
    """True when the wallet placed any position TP/SL order."""

    uses_builder: Optional[bool] = UNSET
    """True when any order went through a builder."""

    top_builder: Optional[str] = UNSET
    """Builder address with the most orders. Omitted when no order used a builder."""

    avg_order_size_usd: Optional[float] = UNSET
    """Average order notional in USD."""

    max_order_size_usd: Optional[float] = UNSET
    """Largest order notional in USD."""

    median_cancel_speed_ms: Optional[float] = UNSET
    """Median time from placement to cancel, in milliseconds."""

    active_hours: Optional[int] = UNSET
    """Hours with at least one order."""

    total_fills: Optional[int] = UNSET
    """Fills."""

    total_volume_usd: Optional[float] = UNSET
    """Fill volume in USD."""

    maker_ratio: Optional[float] = UNSET
    """Share of fill volume that was maker volume."""

    long_short_ratio: Optional[float] = UNSET
    """Buy volume divided by sell volume (0 when there is no sell volume). Not bounded by 1."""

    buy_volume_usd: Optional[float] = UNSET
    """Buy fill volume in USD."""

    sell_volume_usd: Optional[float] = UNSET
    """Sell fill volume in USD."""

    total_fees_usd: Optional[float] = UNSET
    """Fees paid, net of rebates."""

    realized_pnl_usd: Optional[float] = UNSET
    """Realized PnL from closing fills."""

    liquidation_count: Optional[int] = UNSET
    """Fills that were liquidations."""

    max_single_fill_usd: Optional[float] = UNSET
    """Largest single fill in USD."""

    unique_fill_coins: Optional[int] = UNSET
    """Markets with fills."""

    uses_twap: Optional[bool] = UNSET
    """True when any fill came from a TWAP."""

    twap_fill_ratio: Optional[float] = UNSET
    """Share of fills that came from a TWAP."""

    uses_cloid: Optional[bool] = UNSET
    """True when any fill carried a client order ID."""

    cloid_ratio: Optional[float] = UNSET
    """Share of fills that carried a client order ID."""

    uses_priority_gas: Optional[bool] = UNSET
    """True when any fill paid priority gas."""

    total_priority_gas_paid: Optional[float] = UNSET
    """Priority gas paid."""

    total_builder_fees_paid: Optional[float] = UNSET
    """Builder and deployer fees paid."""


class WalletProfileMetricsDict(TypedDict):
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
