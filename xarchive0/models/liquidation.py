from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Liquidation(SdkBaseModel):
    """Liquidation event"""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime
    """Liquidation timestamp (UTC)"""

    liquidated_user: str
    """Address of the user who was liquidated"""

    liquidator_user: str
    """Address of the liquidator (counterparty)"""

    price: str
    """Price at which the liquidation was executed"""

    size: str
    """Size of the liquidated position"""

    side: str
    """Exchange side code for the liquidation-related fill (``A``/``B``). Use ``direction`` for close/open
    interpretation, especially on HIP-3."""

    mark_price: OptionalNullable[str] = UNSET
    """Mark price at time of liquidation"""

    closed_pnl: OptionalNullable[str] = UNSET
    """Realized PnL from the liquidation (usually negative)"""

    direction: OptionalNullable[str] = UNSET
    """Upstream direction label (for example ``Close Long``, ``Close Short``; HIP-3 can also emit ``Open Long``, ``Open
    Short``, or rare unclassified values such as ``Long > Short``)"""

    trade_id: OptionalNullable[int] = UNSET
    """Trade ID for this liquidation"""

    tx_hash: OptionalNullable[str] = UNSET
    """Blockchain transaction hash"""


class LiquidationDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime
    liquidated_user: str
    liquidator_user: str
    price: str
    size: str
    side: str
    mark_price: NotRequired[str | None]
    closed_pnl: NotRequired[str | None]
    direction: NotRequired[str | None]
    trade_id: NotRequired[int | None]
    tx_hash: NotRequired[str | None]
