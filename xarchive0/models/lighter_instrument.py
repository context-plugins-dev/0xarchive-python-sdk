from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.market_type import MarketTypeOrStr
from .enums.status0_x_archive_lighter_instruments_api import Status0XArchiveLighterInstrumentsApiOrStr


class LighterInstrument(SdkBaseModel):
    """Trading instrument specification (Lighter). Different schema from Hyperliquid Instrument."""

    symbol: str
    """Instrument symbol"""

    market_id: int
    """Unique market identifier"""

    market_type: MarketTypeOrStr
    """Type of market"""

    status: Status0XArchiveLighterInstrumentsApiOrStr
    """Market status"""

    taker_fee: float
    """Taker fee rate (e.g., 0.0004 = 0.04%)"""

    maker_fee: float
    """Maker fee rate (can be negative for rebates)"""

    liquidation_fee: float
    """Liquidation fee rate"""

    min_base_amount: float
    """Minimum order size in base currency"""

    min_quote_amount: float
    """Minimum order value in quote currency"""

    size_decimals: int
    """Size decimal precision"""

    price_decimals: int
    """Price decimal precision"""

    quote_decimals: int
    """Quote currency decimal precision"""

    is_active: bool
    """Whether the instrument is currently tradeable"""


class LighterInstrumentDict(TypedDict):
    symbol: str
    market_id: int
    market_type: MarketTypeOrStr
    status: Status0XArchiveLighterInstrumentsApiOrStr
    taker_fee: float
    maker_fee: float
    liquidation_fee: float
    min_base_amount: float
    min_quote_amount: float
    size_decimals: int
    price_decimals: int
    quote_decimals: int
    is_active: bool
