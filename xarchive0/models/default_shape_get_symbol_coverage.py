from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .meta import Meta, MetaDict
from .symbol_data_type_coverage import SymbolDataTypeCoverage, SymbolDataTypeCoverageDict


class DefaultShapeGetSymbolCoverage(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    exchange: str
    """Exchange name"""

    symbol: str
    """Symbol name"""

    data_types: dict[str, SymbolDataTypeCoverage]
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetSymbolCoverageDict(TypedDict):
    exchange: str
    symbol: str
    data_types: dict[str, SymbolDataTypeCoverageDict]
    success: Literal[True]
    meta: MetaDict
