from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .coverage_gap import CoverageGap, CoverageGapDict
from .data_cadence import DataCadence, DataCadenceDict


class SymbolDataTypeCoverage(SdkBaseModel):
    """Coverage for a symbol and data type"""

    earliest: RFC3339DateTime
    latest: RFC3339DateTime
    total_records: int
    completeness: float
    """24-hour completeness percentage (0-100)"""

    historical_coverage: OptionalNullable[float] = UNSET
    """Historical coverage percentage (0-100) based on hours with data / total hours in range"""

    gaps: list[CoverageGap]
    """Detected data gaps within the requested time window"""

    cadence: Optional[DataCadence] = UNSET
    """Empirical data cadence measurement (present when sufficient data exists)"""


class SymbolDataTypeCoverageDict(TypedDict):
    earliest: RFC3339DateTime
    latest: RFC3339DateTime
    total_records: int
    completeness: float
    historical_coverage: NotRequired[float | None]
    gaps: list[CoverageGapDict]
    cadence: NotRequired[DataCadenceDict]
