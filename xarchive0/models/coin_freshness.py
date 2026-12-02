from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_type_freshness import DataTypeFreshness, DataTypeFreshnessDict


class CoinFreshness(SdkBaseModel):
    """Shared route-family freshness shape. Unsupported data-type buckets may be omitted; consult the operation
    description for each family."""

    symbol: str
    """Trading pair symbol"""

    coin: str
    """Trading pair symbol (deprecated, use symbol instead)"""

    exchange: str
    """Exchange name"""

    measured_at: RFC3339DateTime
    """When the freshness was measured"""

    orderbook: Optional[DataTypeFreshness] = UNSET
    """Freshness information for a single data type"""

    trades: Optional[DataTypeFreshness] = UNSET
    """Freshness information for a single data type"""

    funding: Optional[DataTypeFreshness] = UNSET
    """Freshness information for a single data type"""

    open_interest: Optional[DataTypeFreshness] = UNSET
    """Freshness information for a single data type"""

    liquidations: Optional[DataTypeFreshness] = UNSET
    """Freshness information for a single data type"""


class CoinFreshnessDict(TypedDict):
    symbol: str
    coin: str
    exchange: str
    measured_at: RFC3339DateTime
    orderbook: NotRequired[DataTypeFreshnessDict]
    trades: NotRequired[DataTypeFreshnessDict]
    funding: NotRequired[DataTypeFreshnessDict]
    open_interest: NotRequired[DataTypeFreshnessDict]
    liquidations: NotRequired[DataTypeFreshnessDict]
