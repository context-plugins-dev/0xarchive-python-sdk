from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class CoinSummary(SdkBaseModel):
    """Shared market-summary shape. Route families omit unsupported optional fields; consult the operation description
    for family-specific applicability."""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime | None
    """Time of the market data the summary is built from (UTC): the market-context sample its prices, open interest and
    funding come from. When the open-interest and funding samples differ, the older of the two; HIP-4 has no funding and
    uses the open-interest sample. Trailing 24-hour totals do not set it. Never the request time. ``null`` when no
    market data was available."""

    mark_price: OptionalNullable[str] = UNSET
    """Current mark price"""

    oracle_price: OptionalNullable[str] = UNSET
    """Current oracle price"""

    mid_price: OptionalNullable[str] = UNSET
    """Current mid price"""

    funding_rate: OptionalNullable[str] = UNSET
    """Current funding rate"""

    premium: OptionalNullable[str] = UNSET
    """Current premium"""

    open_interest: OptionalNullable[str] = UNSET
    """Current open interest"""

    volume_24h: OptionalNullable[str] = UNSET
    """24-hour notional volume"""

    liquidation_volume_24h: OptionalNullable[float] = UNSET
    """Total 24h liquidation volume in USD"""

    long_liquidation_volume_24h: OptionalNullable[float] = UNSET
    """Long 24h liquidation volume in USD"""

    short_liquidation_volume_24h: OptionalNullable[float] = UNSET
    """Short 24h liquidation volume in USD"""


class CoinSummaryDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime | None
    mark_price: NotRequired[str | None]
    oracle_price: NotRequired[str | None]
    mid_price: NotRequired[str | None]
    funding_rate: NotRequired[str | None]
    premium: NotRequired[str | None]
    open_interest: NotRequired[str | None]
    volume_24h: NotRequired[str | None]
    liquidation_volume_24h: NotRequired[float | None]
    long_liquidation_volume_24h: NotRequired[float | None]
    short_liquidation_volume_24h: NotRequired[float | None]
