from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_latency import ApiLatency, ApiLatencyDict
from .data_freshness import DataFreshness, DataFreshnessDict
from .web_socket_latency import WebSocketLatency, WebSocketLatencyDict


class ExchangeLatency(SdkBaseModel):
    """Latency metrics for an exchange"""

    websocket: Optional[WebSocketLatency] = UNSET
    rest_api: Optional[ApiLatency] = UNSET
    data_freshness: Optional[DataFreshness] = UNSET
    """Data freshness metrics"""


class ExchangeLatencyDict(TypedDict):
    websocket: NotRequired[WebSocketLatencyDict]
    rest_api: NotRequired[ApiLatencyDict]
    data_freshness: NotRequired[DataFreshnessDict]
