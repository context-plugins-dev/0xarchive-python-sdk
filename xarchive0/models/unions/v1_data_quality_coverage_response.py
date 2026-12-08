from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_data_quality_coverage import (
    DefaultShapeGetDataQualityCoverage,
    DefaultShapeGetDataQualityCoverageDict,
)
from ..version20261001_get_data_quality_coverage import (
    Version20261001GetDataQualityCoverage,
    Version20261001GetDataQualityCoverageDict,
)

V1DataQualityCoverageResponse: TypeAlias = Annotated[
    Version20261001GetDataQualityCoverage | DefaultShapeGetDataQualityCoverage | Unknown,
    Field(union_mode="left_to_right"),
]

V1DataQualityCoverageResponseDict: TypeAlias = (
    Version20261001GetDataQualityCoverageDict | DefaultShapeGetDataQualityCoverageDict
)
