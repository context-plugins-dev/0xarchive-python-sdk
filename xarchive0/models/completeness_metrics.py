from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompletenessMetrics(SdkBaseModel):
    orderbook: Optional[float] = UNSET
    fills: Optional[float] = UNSET
    funding: Optional[float] = UNSET
    overall: Optional[float] = UNSET


class CompletenessMetricsDict(TypedDict):
    orderbook: NotRequired[float]
    fills: NotRequired[float]
    funding: NotRequired[float]
    overall: NotRequired[float]
