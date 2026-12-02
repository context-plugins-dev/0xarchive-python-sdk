from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sla_actual import SlaActual, SlaActualDict
from .sla_targets import SlaTargets, SlaTargetsDict


class SlaResponse(SdkBaseModel):
    """SLA compliance response"""

    period: Optional[str] = UNSET
    """Period covered (e.g., '2026-01')"""

    sla_targets: Optional[SlaTargets] = UNSET
    actual: Optional[SlaActual] = UNSET
    incidents_this_period: Optional[int] = UNSET
    total_downtime_minutes: Optional[int] = UNSET


class SlaResponseDict(TypedDict):
    period: NotRequired[str]
    sla_targets: NotRequired[SlaTargetsDict]
    actual: NotRequired[SlaActualDict]
    incidents_this_period: NotRequired[int]
    total_downtime_minutes: NotRequired[int]
