from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .exchange_latency import ExchangeLatency, ExchangeLatencyDict


class LatencyResponse(SdkBaseModel):
    """Latency metrics response"""

    measured_at: Optional[RFC3339DateTime] = UNSET
    exchanges: Optional[dict[str, ExchangeLatency]] = UNSET


class LatencyResponseDict(TypedDict):
    measured_at: NotRequired[RFC3339DateTime]
    exchanges: NotRequired[dict[str, ExchangeLatencyDict]]
