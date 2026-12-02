from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.side10_x_archive_hyperliquid_spot_api import Side10XArchiveHyperliquidSpotApiOrStr


class Trade0XArchiveHyperliquidSpotApi(SdkBaseModel):
    """Trade/fill record with full execution details"""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    side: Side10XArchiveHyperliquidSpotApiOrStr
    """Trade side: 'B' (buy) or 'A' (sell/ask)"""

    price: str
    """Execution price"""

    size: str
    """Trade size"""

    timestamp: RFC3339DateTime
    """Execution timestamp (UTC)"""

    tx_hash: OptionalNullable[str] = UNSET
    """Blockchain transaction hash"""

    trade_id: OptionalNullable[int] = UNSET
    """Unique trade ID"""

    order_id: OptionalNullable[int] = UNSET
    """Associated order ID"""

    crossed: OptionalNullable[bool] = UNSET
    """True if taker (crossed the spread), false if maker"""

    fee: OptionalNullable[str] = UNSET
    """Trading fee amount"""

    fee_token: OptionalNullable[str] = UNSET
    """Fee denomination (e.g., USDC)"""

    closed_pnl: OptionalNullable[str] = UNSET
    """Realized PnL if closing a position"""

    direction: OptionalNullable[str] = UNSET
    """Position direction (e.g., 'Open Long', 'Close Short', 'Long > Short')"""

    start_position: OptionalNullable[str] = UNSET
    """Position size before this trade"""

    user_address: OptionalNullable[str] = UNSET
    """User's wallet address"""

    maker_address: OptionalNullable[str] = UNSET
    """Maker's wallet address (the resting order)"""

    taker_address: OptionalNullable[str] = UNSET
    """Taker's wallet address (crossed the spread)"""

    builder_address: OptionalNullable[str] = UNSET
    """Builder address that routed this order. Present only when the order was placed through a builder."""

    builder_fee: OptionalNullable[str] = UNSET
    """Builder fee charged on this fill, paid to the builder (in quote currency, typically USDC). Present only when
    builder_address is set."""

    deployer_fee: OptionalNullable[str] = UNSET
    """HIP-3 deployer fee share on this fill (in quote currency). Negative for the maker side (rebate), positive for the
    taker side. Present only on HIP-3 fills."""

    priority_gas: OptionalNullable[float] = UNSET
    """Priority fee burned in HYPE (not USDC) for write priority on the Hyperliquid validator queue. Independent of
    builder_fee and deployer_fee — paid to the network, not to a builder or deployer. Present only when the order paid
    for priority."""

    cloid: OptionalNullable[str] = UNSET
    """Client order ID"""

    twap_id: OptionalNullable[int] = UNSET
    """TWAP execution ID"""


class Trade0XArchiveHyperliquidSpotApiDict(TypedDict):
    symbol: str
    coin: str
    side: Side10XArchiveHyperliquidSpotApiOrStr
    price: str
    size: str
    timestamp: RFC3339DateTime
    tx_hash: NotRequired[str | None]
    trade_id: NotRequired[int | None]
    order_id: NotRequired[int | None]
    crossed: NotRequired[bool | None]
    fee: NotRequired[str | None]
    fee_token: NotRequired[str | None]
    closed_pnl: NotRequired[str | None]
    direction: NotRequired[str | None]
    start_position: NotRequired[str | None]
    user_address: NotRequired[str | None]
    maker_address: NotRequired[str | None]
    taker_address: NotRequired[str | None]
    builder_address: NotRequired[str | None]
    builder_fee: NotRequired[str | None]
    deployer_fee: NotRequired[str | None]
    priority_gas: NotRequired[float | None]
    cloid: NotRequired[str | None]
    twap_id: NotRequired[int | None]
