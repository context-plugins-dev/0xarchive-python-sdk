from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SlaTargets(SdkBaseModel):
    uptime: Optional[float] = UNSET
    """Uptime target percentage"""

    data_completeness: Optional[float] = UNSET
    """Data completeness target percentage"""

    api_latency_p99_ms: Optional[int] = UNSET
    """API P99 latency target in ms"""


class SlaTargetsDict(TypedDict):
    uptime: NotRequired[float]
    data_completeness: NotRequired[float]
    api_latency_p99_ms: NotRequired[int]
