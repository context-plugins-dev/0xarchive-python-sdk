from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Hip3Instrument(SdkBaseModel):
    """HIP-3 Builder Perps instrument with latest market data. Derived from live open interest data."""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Full coin name (e.g., km:US500, xyz:XYZ100) (deprecated, use symbol instead)"""

    namespace: str
    """Builder namespace (e.g., km, xyz)"""

    ticker: str
    """Ticker within the namespace (e.g., US500, XYZ100)"""

    mark_price: OptionalNullable[float] = UNSET
    """Latest mark price"""

    open_interest: OptionalNullable[float] = UNSET
    """Latest open interest"""

    mid_price: OptionalNullable[float] = UNSET
    """Latest mid price"""

    latest_timestamp: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp of latest data point"""


class Hip3InstrumentDict(TypedDict):
    symbol: str
    coin: str
    namespace: str
    ticker: str
    mark_price: NotRequired[float | None]
    open_interest: NotRequired[float | None]
    mid_price: NotRequired[float | None]
    latest_timestamp: NotRequired[RFC3339DateTime | None]
