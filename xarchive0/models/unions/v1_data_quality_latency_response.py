from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_latency_metrics import DefaultShapeGetLatencyMetrics, DefaultShapeGetLatencyMetricsDict
from ..version20261001_get_latency_metrics import Version20261001GetLatencyMetrics, Version20261001GetLatencyMetricsDict

V1DataQualityLatencyResponse: TypeAlias = Annotated[
    Version20261001GetLatencyMetrics | DefaultShapeGetLatencyMetrics | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityLatencyResponseDict: TypeAlias = Version20261001GetLatencyMetricsDict | DefaultShapeGetLatencyMetricsDict
