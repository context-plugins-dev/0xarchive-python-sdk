from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .symbol_data_type_coverage import SymbolDataTypeCoverage, SymbolDataTypeCoverageDict


class SymbolCoverageResponse(SdkBaseModel):
    """Per-symbol coverage response with gap detection"""

    exchange: str
    """Exchange name"""

    symbol: str
    """Symbol name"""

    data_types: dict[str, SymbolDataTypeCoverage]


class SymbolCoverageResponseDict(TypedDict):
    exchange: str
    symbol: str
    data_types: dict[str, SymbolDataTypeCoverageDict]
