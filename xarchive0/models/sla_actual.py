from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .completeness_metrics import CompletenessMetrics, CompletenessMetricsDict
from .enums.completeness_status import CompletenessStatusOrStr
from .enums.latency_status import LatencyStatusOrStr
from .enums.uptime_status import UptimeStatusOrStr


class SlaActual(SdkBaseModel):
    uptime: Optional[float] = UNSET
    uptime_status: Optional[UptimeStatusOrStr] = UNSET
    data_completeness: Optional[CompletenessMetrics] = UNSET
    completeness_status: Optional[CompletenessStatusOrStr] = UNSET
    api_latency_p99_ms: Optional[int] = UNSET
    latency_status: Optional[LatencyStatusOrStr] = UNSET


class SlaActualDict(TypedDict):
    uptime: NotRequired[float]
    uptime_status: NotRequired[UptimeStatusOrStr]
    data_completeness: NotRequired[CompletenessMetricsDict]
    completeness_status: NotRequired[CompletenessStatusOrStr]
    api_latency_p99_ms: NotRequired[int]
    latency_status: NotRequired[LatencyStatusOrStr]
