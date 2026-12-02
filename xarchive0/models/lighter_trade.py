from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.side0_x_archive_lighter_on_robinhood_chain_trades_api import (
    Side0XArchiveLighterOnRobinhoodChainTradesApiOrStr,
)
from .enums.source0_x_archive_lighter_on_robinhood_chain_trades_api import (
    Source0XArchiveLighterOnRobinhoodChainTradesApiOrStr,
)


class LighterTrade(SdkBaseModel):
    """Lighter trade (fill) record. Canonical rows (``source: "bucket"``) come from the daily reconcile of the
    deployment's published trade history (the Lighter Foundation export for Lighter mainnet, the venue trade export for
    Lighter on Robinhood Chain) and carry full enrichment. The ``/recent`` endpoint serves preliminary real-time rows
    (``source: "ws"``) without fee/tx_hash/order_id/realized_pnl and the other bucket-only enrichment fields until the
    daily reconcile finalizes them."""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    symbol: str
    """Trading pair symbol"""

    side: Side0XArchiveLighterOnRobinhoodChainTradesApiOrStr
    """Trade side of the account this row belongs to: 'B' (buy) or 'A' (sell/ask)"""

    price: str
    """Execution price"""

    size: str
    """Trade size in base units"""

    timestamp: RFC3339DateTime
    """Execution timestamp (UTC)"""

    tx_hash: OptionalNullable[str] = UNSET
    """Lighter settlement transaction hash (fixed-width hex). Canonical rows only."""

    trade_id: int
    """Unique Lighter trade ID. Each trade produces two rows (one per counterparty) sharing this ID."""

    order_id: OptionalNullable[int] = UNSET
    """Order ID of this account's order. Canonical rows only."""

    crossed: bool
    """True if this account was the taker (crossed the spread), false if maker"""

    fee: OptionalNullable[str] = UNSET
    """This account's fee for the fill. Canonical rows only."""

    account_index: Optional[str] = UNSET
    """Lighter numeric account index this row belongs to (serialized as a string)"""

    source: Source0XArchiveLighterOnRobinhoodChainTradesApiOrStr
    """Row provenance: 'bucket' = canonical (finalized by the daily reconcile of the deployment's published trade
    history), 'ws' = preliminary real-time capture"""

    position_size_before: OptionalNullable[float] = UNSET
    """This account's signed position size before the fill (long positive, short negative)"""

    position_size_after: OptionalNullable[float] = UNSET
    """Signed position size after the fill (derived: position_size_before plus/minus size by side)"""

    entry_quote_before: OptionalNullable[float] = UNSET
    """This account's position entry quote value before the fill"""

    initial_margin_fraction_before: OptionalNullable[float] = UNSET
    """This account's initial margin fraction before the fill"""

    allocated_margin_before: OptionalNullable[float] = UNSET
    """Isolated-margin allocation before the fill (0 for cross)"""

    allocated_margin_after: OptionalNullable[float] = UNSET
    """Isolated-margin allocation after the fill (0 for cross)"""

    position_sign_changed: OptionalNullable[bool] = UNSET
    """True if the fill flipped this account's position between long and short"""

    trade_type: OptionalNullable[str] = UNSET
    """Upstream trade type. Canonical rows only."""

    is_maker: OptionalNullable[bool] = UNSET
    """True if this account was the maker. Canonical rows only."""

    counterparty_address: OptionalNullable[str] = UNSET
    """Counterparty's Lighter account index (serialized as a string). Canonical rows only."""

    client_id: OptionalNullable[int] = UNSET
    """Client-assigned order ID. Canonical rows only."""

    realized_pnl: OptionalNullable[float] = UNSET
    """Matching-engine realized PnL for this fill. Canonical rows only."""

    integrator_fee: OptionalNullable[float] = UNSET
    """Integrator fee charged on the fill. Canonical rows only."""

    fee_account_id: OptionalNullable[int] = UNSET
    """Account credited with the fee. Canonical rows only."""

    l2_block_height: OptionalNullable[int] = UNSET
    """Lighter L2 block height containing the trade. Canonical rows only."""

    transaction_time_us: OptionalNullable[int] = UNSET
    """Intra-block transaction time in microseconds. Canonical rows only."""

    usdc_amount: OptionalNullable[float] = UNSET
    """Notional value of the fill in USDC. Canonical rows only."""


class LighterTradeDict(TypedDict):
    coin: str
    symbol: str
    side: Side0XArchiveLighterOnRobinhoodChainTradesApiOrStr
    price: str
    size: str
    timestamp: RFC3339DateTime
    tx_hash: NotRequired[str | None]
    trade_id: int
    order_id: NotRequired[int | None]
    crossed: bool
    fee: NotRequired[str | None]
    account_index: NotRequired[str]
    source: Source0XArchiveLighterOnRobinhoodChainTradesApiOrStr
    position_size_before: NotRequired[float | None]
    position_size_after: NotRequired[float | None]
    entry_quote_before: NotRequired[float | None]
    initial_margin_fraction_before: NotRequired[float | None]
    allocated_margin_before: NotRequired[float | None]
    allocated_margin_after: NotRequired[float | None]
    position_sign_changed: NotRequired[bool | None]
    trade_type: NotRequired[str | None]
    is_maker: NotRequired[bool | None]
    counterparty_address: NotRequired[str | None]
    client_id: NotRequired[int | None]
    realized_pnl: NotRequired[float | None]
    integrator_fee: NotRequired[float | None]
    fee_account_id: NotRequired[int | None]
    l2_block_height: NotRequired[int | None]
    transaction_time_us: NotRequired[int | None]
    usdc_amount: NotRequired[float | None]
