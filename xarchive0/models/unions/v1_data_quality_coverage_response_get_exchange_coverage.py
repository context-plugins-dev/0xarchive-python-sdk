from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_exchange_coverage import DefaultShapeGetExchangeCoverage, DefaultShapeGetExchangeCoverageDict
from ..version20261001_get_exchange_coverage import (
    Version20261001GetExchangeCoverage,
    Version20261001GetExchangeCoverageDict,
)

V1DataQualityCoverageResponseGetExchangeCoverage: TypeAlias = Annotated[
    Version20261001GetExchangeCoverage | DefaultShapeGetExchangeCoverage | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityCoverageResponseGetExchangeCoverageDict: TypeAlias = (
    Version20261001GetExchangeCoverageDict | DefaultShapeGetExchangeCoverageDict
)
