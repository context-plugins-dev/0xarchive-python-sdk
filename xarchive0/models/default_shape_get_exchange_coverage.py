from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_type_coverage import DataTypeCoverage, DataTypeCoverageDict
from .meta import Meta, MetaDict


class DefaultShapeGetExchangeCoverage(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    exchange: Optional[str] = UNSET
    """Exchange name"""

    data_types: Optional[dict[str, DataTypeCoverage]] = UNSET
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetExchangeCoverageDict(TypedDict):
    exchange: NotRequired[str]
    data_types: NotRequired[dict[str, DataTypeCoverageDict]]
    success: Literal[True]
    meta: MetaDict
