from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LighterLiquidation(SdkBaseModel):
    """Native Lighter liquidation event. Raw ask/bid account fields are preserved instead of a derived
    ``liquidated_user``: the upstream payload does not reliably flag which side was liquidated, so the liquidated side
    is derived at read time from position signs. Margin and fee integer fields are raw upstream units."""

    symbol: str
    """Trading pair symbol"""

    timestamp: int
    """Liquidation timestamp in Unix epoch milliseconds"""

    transaction_time_us: int
    """Intra-block transaction time in microseconds"""

    trade_id: int
    """Unique Lighter trade ID of the liquidation fill"""

    liquidation_type: str
    """Upstream liquidation type"""

    price: float
    """Execution price"""

    size: float
    """Liquidated size in base units"""

    usd_amount: float
    """Notional value of the liquidation in USD"""

    ask_account: str
    """Lighter account index on the ask side (serialized as a string)"""

    bid_account: str
    """Lighter account index on the bid side (serialized as a string)"""

    ask_order_id: int
    """Order ID on the ask side"""

    bid_order_id: int
    """Order ID on the bid side"""

    is_maker_ask: bool
    """True if the maker was on the ask side"""

    taker_position_size_before: float
    """Taker's signed position size before the fill (long positive, short negative)"""

    maker_position_size_before: float
    """Maker's signed position size before the fill"""

    taker_entry_quote_before: float
    """Taker's position entry quote value before the fill"""

    maker_entry_quote_before: float
    """Maker's position entry quote value before the fill"""

    taker_initial_margin_fraction_before: int
    """Taker's initial margin fraction before the fill (raw upstream units)"""

    maker_initial_margin_fraction_before: int
    """Maker's initial margin fraction before the fill (raw upstream units)"""

    taker_allocated_margin_usdc_before: int
    """Taker's isolated-margin USDC allocation before the fill (raw upstream units)"""

    taker_allocated_margin_usdc_after: int
    """Taker's isolated-margin USDC allocation after the fill (raw upstream units)"""

    maker_allocated_margin_usdc_before: int
    """Maker's isolated-margin USDC allocation before the fill (raw upstream units)"""

    maker_allocated_margin_usdc_after: int
    """Maker's isolated-margin USDC allocation after the fill (raw upstream units)"""

    taker_fee: int
    """Taker fee (raw upstream units)"""

    maker_fee: int
    """Maker fee (raw upstream units)"""

    taker_position_sign_changed: bool
    """True if the fill flipped the taker's position between long and short"""

    maker_position_sign_changed: bool
    """True if the fill flipped the maker's position between long and short"""

    block_height: int
    """Lighter L2 block height containing the liquidation"""

    tx_hash: str
    """Lighter settlement transaction hash (fixed-width hex)"""

    raw_json: str
    """Raw upstream payload as received from Lighter."""

    source: str
    """Row provenance"""


class LighterLiquidationDict(TypedDict):
    symbol: str
    timestamp: int
    transaction_time_us: int
    trade_id: int
    liquidation_type: str
    price: float
    size: float
    usd_amount: float
    ask_account: str
    bid_account: str
    ask_order_id: int
    bid_order_id: int
    is_maker_ask: bool
    taker_position_size_before: float
    maker_position_size_before: float
    taker_entry_quote_before: float
    maker_entry_quote_before: float
    taker_initial_margin_fraction_before: int
    maker_initial_margin_fraction_before: int
    taker_allocated_margin_usdc_before: int
    taker_allocated_margin_usdc_after: int
    maker_allocated_margin_usdc_before: int
    maker_allocated_margin_usdc_after: int
    taker_fee: int
    maker_fee: int
    taker_position_sign_changed: bool
    maker_position_sign_changed: bool
    block_height: int
    tx_hash: str
    raw_json: str
    source: str
