from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_symbol_coverage import DefaultShapeGetSymbolCoverage, DefaultShapeGetSymbolCoverageDict
from ..version20261001_get_symbol_coverage import Version20261001GetSymbolCoverage, Version20261001GetSymbolCoverageDict

V1DataQualityCoverageResponseGetSymbolCoverage: TypeAlias = Annotated[
    DefaultShapeGetSymbolCoverage | Version20261001GetSymbolCoverage | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityCoverageResponseGetSymbolCoverageDict: TypeAlias = (
    DefaultShapeGetSymbolCoverageDict | Version20261001GetSymbolCoverageDict
)
