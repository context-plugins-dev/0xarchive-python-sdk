from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort(str, Enum):
    TOTAL_ORDERS = "total_orders"
    TOTAL_FILLS = "total_fills"
    TOTAL_VOLUME = "total_volume"
    TOTAL_VOLUME_USD = "total_volume_usd"
    CANCEL_RATE = "cancel_rate"
    FILL_RATE = "fill_rate"
    MAKER_RATIO = "maker_ratio"
    AVG_ORDER_SIZE_USD = "avg_order_size_usd"
    AVG_ORDER_NOTIONAL = "avg_order_notional"
    MAX_ORDER_SIZE_USD = "max_order_size_usd"
    MAX_ORDER_NOTIONAL = "max_order_notional"
    ACTIVE_HOURS = "active_hours"
    UNIQUE_COINS = "unique_coins"
    TOTAL_FEES = "total_fees"
    TOTAL_FEES_USD = "total_fees_usd"
    REALIZED_PNL = "realized_pnl"
    REALIZED_PNL_USD = "realized_pnl_usd"
    MEDIAN_CANCEL_SPEED_MS = "median_cancel_speed_ms"
    TWAP_FILLS = "twap_fills"
    TOTAL_PRIORITY_GAS = "total_priority_gas"
    TOTAL_PRIORITY_GAS_PAID = "total_priority_gas_paid"
    TOTAL_BUILDER_FEES = "total_builder_fees"
    TOTAL_BUILDER_FEES_PAID = "total_builder_fees_paid"

    __str__ = str.__str__


SortOrStr: TypeAlias = Annotated[Sort | str, open_enum_validator(Sort)]
