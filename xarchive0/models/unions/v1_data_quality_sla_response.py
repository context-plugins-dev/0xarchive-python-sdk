from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_sla_metrics import DefaultShapeGetSlaMetrics, DefaultShapeGetSlaMetricsDict
from ..version20261001_get_sla_metrics import Version20261001GetSlaMetrics, Version20261001GetSlaMetricsDict

V1DataQualitySlaResponse: TypeAlias = Annotated[
    Version20261001GetSlaMetrics | DefaultShapeGetSlaMetrics | Unknown, Field(union_mode="left_to_right")
]

V1DataQualitySlaResponseDict: TypeAlias = Version20261001GetSlaMetricsDict | DefaultShapeGetSlaMetricsDict
