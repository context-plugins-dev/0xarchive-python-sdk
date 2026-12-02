from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class LiquidationVolume(SdkBaseModel):
    """Aggregated liquidation volume for a time bucket"""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    timestamp: RFC3339DateTime
    """Bucket start timestamp (UTC)"""

    total_usd: float
    """Total liquidation volume in USD"""

    long_usd: float
    """Long liquidation volume in USD"""

    short_usd: float
    """Short liquidation volume in USD"""

    count: int
    """Total number of liquidations"""

    long_count: int
    """Number of long liquidations"""

    short_count: int
    """Number of short liquidations"""


class LiquidationVolumeDict(TypedDict):
    symbol: str
    coin: str
    timestamp: RFC3339DateTime
    total_usd: float
    long_usd: float
    short_usd: float
    count: int
    long_count: int
    short_count: int
