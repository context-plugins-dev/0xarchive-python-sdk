from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class OpenInterest(SdkBaseModel):
    """Open interest snapshot with market context"""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime
    """Snapshot timestamp (UTC)"""

    open_interest: str
    """Total open interest in contracts"""

    mark_price: OptionalNullable[str] = UNSET
    """Mark price used for liquidations"""

    oracle_price: OptionalNullable[str] = UNSET
    """Oracle price from external feed"""

    day_ntl_volume: OptionalNullable[str] = UNSET
    """24-hour notional volume"""

    prev_day_price: OptionalNullable[str] = UNSET
    """Price 24 hours ago"""

    mid_price: OptionalNullable[str] = UNSET
    """Current mid price"""

    impact_bid_price: OptionalNullable[str] = UNSET
    """Impact bid price for liquidations"""

    impact_ask_price: OptionalNullable[str] = UNSET
    """Impact ask price for liquidations"""


class OpenInterestDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime
    open_interest: str
    mark_price: NotRequired[str | None]
    oracle_price: NotRequired[str | None]
    day_ntl_volume: NotRequired[str | None]
    prev_day_price: NotRequired[str | None]
    mid_price: NotRequired[str | None]
    impact_bid_price: NotRequired[str | None]
    impact_ask_price: NotRequired[str | None]
