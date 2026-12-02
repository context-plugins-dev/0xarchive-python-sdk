from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_type_coverage import DataTypeCoverage, DataTypeCoverageDict


class ExchangeCoverageResponse(SdkBaseModel):
    """Coverage for a single exchange"""

    exchange: Optional[str] = UNSET
    """Exchange name"""

    data_types: Optional[dict[str, DataTypeCoverage]] = UNSET


class ExchangeCoverageResponseDict(TypedDict):
    exchange: NotRequired[str]
    data_types: NotRequired[dict[str, DataTypeCoverageDict]]
