from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.direction import DirectionOrStr


class FundingPayment(SdkBaseModel):
    """One hourly funding settlement of one position of a wallet."""

    timestamp: RFC3339DateTime
    """Settlement time (UTC)."""

    symbol: str
    """Market symbol (HIP-3: ``dex:COIN``)."""

    coin: str
    """Alias of ``symbol``."""

    dex: Optional[str] = UNSET
    """HIP-3 only: dex of the market."""

    position_size: str | None
    """Signed position size at settlement, in base units. Negative is short."""

    funding_rate: str | None
    """Hourly funding rate that settled, as a fraction (up to 10 decimals)."""

    funding_amount: str | None
    """The wallet's funding cash flow in the market's collateral, 6 decimals: positive when received, negative when
    paid."""

    direction: DirectionOrStr
    """``received`` or ``paid``, following the sign of ``funding_amount``; ``none`` when the payment rounds to zero."""

    block_number: Optional[int] = UNSET
    """Hyperliquid block of the settlement. Omitted when unknown."""


class FundingPaymentDict(TypedDict):
    timestamp: RFC3339DateTime
    symbol: str
    coin: str
    dex: NotRequired[str]
    position_size: str | None
    funding_rate: str | None
    funding_amount: str | None
    direction: DirectionOrStr
    block_number: NotRequired[int]
