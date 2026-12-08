from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .exchange_latency import ExchangeLatency, ExchangeLatencyDict
from .meta import Meta, MetaDict


class DefaultShapeGetLatencyMetrics(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    measured_at: Optional[RFC3339DateTime] = UNSET
    exchanges: Optional[dict[str, ExchangeLatency]] = UNSET
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetLatencyMetricsDict(TypedDict):
    measured_at: NotRequired[RFC3339DateTime]
    exchanges: NotRequired[dict[str, ExchangeLatencyDict]]
    success: Literal[True]
    meta: MetaDict
