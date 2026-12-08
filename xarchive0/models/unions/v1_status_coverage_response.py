from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_data_quality_coverage import (
    DefaultShapeGetDataQualityCoverage,
    DefaultShapeGetDataQualityCoverageDict,
)
from ..version202610010_xarchive_system_api import (
    Version202610010XarchiveSystemApi,
    Version202610010XarchiveSystemApiDict,
)

V1StatusCoverageResponse: TypeAlias = Annotated[
    Version202610010XarchiveSystemApi | DefaultShapeGetDataQualityCoverage | Unknown, Field(union_mode="left_to_right")
]

V1StatusCoverageResponseDict: TypeAlias = Version202610010XarchiveSystemApiDict | DefaultShapeGetDataQualityCoverageDict
