from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class DataFreshness(SdkBaseModel):
    """Data freshness metrics"""

    orderbook_lag_ms: OptionalNullable[int] = UNSET
    fills_lag_ms: OptionalNullable[int] = UNSET
    funding_lag_ms: OptionalNullable[int] = UNSET
    oi_lag_ms: OptionalNullable[int] = UNSET


class DataFreshnessDict(TypedDict):
    orderbook_lag_ms: NotRequired[int | None]
    fills_lag_ms: NotRequired[int | None]
    funding_lag_ms: NotRequired[int | None]
    oi_lag_ms: NotRequired[int | None]
