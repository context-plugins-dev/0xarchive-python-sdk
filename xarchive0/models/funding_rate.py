from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class FundingRate(SdkBaseModel):
    """Funding rate record"""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime
    """Funding timestamp (UTC)"""

    funding_rate: str
    """Funding rate as a fractional, non-annualized decimal (e.g., 0.0001 = 0.01%)"""

    premium: OptionalNullable[str] = UNSET
    """Premium component of funding rate"""


class FundingRateDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime
    funding_rate: str
    premium: NotRequired[str | None]
