from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.side0_xarchive_hip3_builder_perps_orders_api import Side0XarchiveHip3BuilderPerpsOrdersApiOrStr


class TwapRecord(SdkBaseModel):
    """One TWAP order status event."""

    timestamp: RFC3339DateTime
    """When the status event happened (RFC 3339, UTC)."""

    block_time: RFC3339DateTime
    """Time of the block that carried the event (RFC 3339, UTC)."""

    block_number: int
    """Hyperliquid block number."""

    twap_id: int
    """TWAP order ID. Every event of one TWAP carries the same ID."""

    status: str
    """``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``, or ``error``."""

    coin: str
    """Market symbol."""

    user_address: str
    """Wallet that placed the TWAP, lowercase."""

    side: Side0XarchiveHip3BuilderPerpsOrdersApiOrStr
    """``B`` (buy) or ``A`` (sell)."""

    size: float
    """Total TWAP size, in base units."""

    executed_size: float
    """Size filled so far, in base units."""

    executed_notional: float
    """Notional filled so far, in quote units."""

    minutes: int
    """TWAP duration in minutes."""

    reduce_only: bool
    """True for a reduce-only TWAP."""

    randomize: bool
    """True when slice timing is randomized."""

    started_at: RFC3339DateTime
    """When the TWAP started (RFC 3339, UTC)."""

    trigger_px: Optional[float] = UNSET
    """Activation trigger price. Omitted for a TWAP without a trigger."""

    trigger_above: Optional[bool] = UNSET
    """True when the TWAP activates at or above ``trigger_px``. Omitted for a TWAP without a trigger."""

    stop_px: Optional[float] = UNSET
    """Price bound that ends the TWAP: the highest price for a buy, the lowest for a sell. Omitted when not set."""


class TwapRecordDict(TypedDict):
    timestamp: RFC3339DateTime
    block_time: RFC3339DateTime
    block_number: int
    twap_id: int
    status: str
    coin: str
    user_address: str
    side: Side0XarchiveHip3BuilderPerpsOrdersApiOrStr
    size: float
    executed_size: float
    executed_notional: float
    minutes: int
    reduce_only: bool
    randomize: bool
    started_at: RFC3339DateTime
    trigger_px: NotRequired[float]
    trigger_above: NotRequired[bool]
    stop_px: NotRequired[float]
