from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.continuity import ContinuityOrStr
from .enums.side0_x_archive_hip3_builder_perps_positions_api import Side0XArchiveHip3BuilderPerpsPositionsApiOrStr


class PositionChange(SdkBaseModel):
    """One leg of the position change log: a trade, liquidation, auto-deleverage, or settlement that changed (or
    touched) a position, with the position before and after. Hyperliquid legs carry ``direction``, ``closed_pnl``,
    ``crossed``, and ``seq``; Lighter legs carry ``realized_pnl``, ``is_maker``, and the Lighter fields at the end."""

    timestamp: RFC3339DateTime
    """Execution time (UTC)."""

    account_index: Optional[str] = UNSET
    """Lighter only: account index as a string."""

    account_kind: Optional[str] = UNSET
    """Lighter only: ``user``, ``insurance``, ``settlement``, or ``system``."""

    symbol: str
    """Market symbol (HIP-3: ``dex:COIN``)."""

    coin: str
    """Alias of ``symbol``."""

    dex: Optional[str] = UNSET
    """HIP-3 only: dex of the market."""

    side: Side0XArchiveHip3BuilderPerpsPositionsApiOrStr
    """Side of this account in the trade, exactly as on the trades routes: ``B`` (buy) or ``A`` (sell)."""

    price: str | None
    """Execution price."""

    size: str | None
    """Traded size in base units."""

    start_position: str | None
    """Signed position size before the leg."""

    end_position: str | None
    """Signed position size after the leg."""

    entry_price_after: str | None
    """Average entry price after the leg. Null when the position is flat after it."""

    event_type: str
    """Effect on the position: ``open``, ``increase``, ``reduce``, ``close``, or ``flip``. Lighter also reports
    ``settlement`` (the settlement counterparty side of a market settlement) and ``unchanged``."""

    cause: str
    """Why the leg happened: ``trade``, ``liquidation``, ``liquidation_counterparty``, ``adl``, ``settlement``, or
    ``unknown``."""

    direction: Optional[str] = UNSET
    """Hyperliquid and HIP-3 only: direction label as reported by Hyperliquid (for example ``Close Short``)."""

    closed_pnl: OptionalNullable[str] = UNSET
    """Hyperliquid and HIP-3 only: realized PnL of the leg in USD."""

    realized_pnl: Optional[str] = UNSET
    """Lighter only: realized PnL of the leg in the quote asset (0 on open and increase)."""

    fee: str | None
    """Fee paid for the leg (negative is a rebate)."""

    fee_token: str
    """Asset the fee is paid in: USDC on Hyperliquid and Lighter mainnet, USDG on Lighter on Robinhood Chain."""

    crossed: Optional[bool] = UNSET
    """Hyperliquid and HIP-3 only: true when this account was the taker."""

    is_maker: Optional[bool] = UNSET
    """Lighter only: true when this account was the maker."""

    trade_id: int
    """Trade ID, shared by both legs of a trade."""

    order_id: int | None
    """Order ID of this account."""

    opened_at: RFC3339DateTime | None
    """Start of the position lifecycle this leg belongs to. Null when it opened before coverage."""

    seq: Optional[int] = UNSET
    """Hyperliquid and HIP-3 only: order of legs that share a timestamp."""

    block_number: Optional[int] = UNSET
    """Hyperliquid and HIP-3 only, present when known (from September 17, 2026): block that executed the leg."""

    event_index: Optional[int] = UNSET
    """Hyperliquid and HIP-3 only, present with ``block_number``: execution order within the block."""

    continuity: ContinuityOrStr
    """``ok`` when ``start_position`` continues the previous leg exactly, ``inferred`` when it was bridged,
    ``first_seen`` for the first leg recorded for the account and market, ``quarantined`` when the chain is broken and
    the leg is held out of position state."""

    position_size_before: Optional[str] = UNSET
    """Lighter only: alias of ``start_position``."""

    position_size_after: Optional[str] = UNSET
    """Lighter only: alias of ``end_position``."""

    fee_rate: OptionalNullable[str] = UNSET
    """Lighter only: fee rate as a decimal ratio."""

    fee_usdc: OptionalNullable[str] = UNSET
    """Lighter only: fee in the quote asset, computed from the notional and the fee rate."""

    usdc_amount: Optional[str] = UNSET
    """Lighter only: notional of the leg in the quote asset."""

    finalized: bool
    """True when the leg is final and will not be re-derived."""


class PositionChangeDict(TypedDict):
    timestamp: RFC3339DateTime
    account_index: NotRequired[str]
    account_kind: NotRequired[str]
    symbol: str
    coin: str
    dex: NotRequired[str]
    side: Side0XArchiveHip3BuilderPerpsPositionsApiOrStr
    price: str | None
    size: str | None
    start_position: str | None
    end_position: str | None
    entry_price_after: str | None
    event_type: str
    cause: str
    direction: NotRequired[str]
    closed_pnl: NotRequired[str | None]
    realized_pnl: NotRequired[str]
    fee: str | None
    fee_token: str
    crossed: NotRequired[bool]
    is_maker: NotRequired[bool]
    trade_id: int
    order_id: int | None
    opened_at: RFC3339DateTime | None
    seq: NotRequired[int]
    block_number: NotRequired[int]
    event_index: NotRequired[int]
    continuity: ContinuityOrStr
    position_size_before: NotRequired[str]
    position_size_after: NotRequired[str]
    fee_rate: NotRequired[str | None]
    fee_usdc: NotRequired[str | None]
    usdc_amount: NotRequired[str]
    finalized: bool
