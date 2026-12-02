from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Candle(SdkBaseModel):
    """OHLCV candle data"""

    timestamp: RFC3339DateTime
    """Candle start timestamp (ISO 8601 UTC)"""

    open: float
    """Opening price"""

    high: float
    """Highest price during interval"""

    low: float
    """Lowest price during interval"""

    close: float
    """Closing price"""

    volume: float
    """Trading volume in base asset"""

    quote_volume: Optional[float] = UNSET
    """Trading volume in quote asset (USD)"""

    trade_count: Optional[int] = UNSET
    """Number of trades in interval"""


class CandleDict(TypedDict):
    timestamp: RFC3339DateTime
    open: float
    high: float
    low: float
    close: float
    volume: float
    quote_volume: NotRequired[float]
    trade_count: NotRequired[int]
