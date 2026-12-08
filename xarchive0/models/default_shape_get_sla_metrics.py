from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta import Meta, MetaDict
from .sla_actual import SlaActual, SlaActualDict
from .sla_targets import SlaTargets, SlaTargetsDict


class DefaultShapeGetSlaMetrics(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    period: Optional[str] = UNSET
    """Period covered (e.g., '2026-01')"""

    sla_targets: Optional[SlaTargets] = UNSET
    actual: Optional[SlaActual] = UNSET
    incidents_this_period: Optional[int] = UNSET
    total_downtime_minutes: Optional[int] = UNSET
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetSlaMetricsDict(TypedDict):
    period: NotRequired[str]
    sla_targets: NotRequired[SlaTargetsDict]
    actual: NotRequired[SlaActualDict]
    incidents_this_period: NotRequired[int]
    total_downtime_minutes: NotRequired[int]
    success: Literal[True]
    meta: MetaDict
