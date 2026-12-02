from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class DataTypeCoverage(SdkBaseModel):
    """Coverage for a data type"""

    earliest: Optional[RFC3339DateTime] = UNSET
    """Earliest available data timestamp"""

    latest: Optional[RFC3339DateTime] = UNSET
    """Latest available data timestamp"""

    total_records: Optional[int] = UNSET
    """Total number of records"""

    symbols: Optional[int] = UNSET
    """Number of symbols with data"""

    resolution: OptionalNullable[str] = UNSET
    """Data resolution (e.g., '1.2s', '1m')"""

    lag: OptionalNullable[str] = UNSET
    """Current data lag"""

    completeness: Optional[float] = UNSET
    """Completeness percentage (0-100)"""


class DataTypeCoverageDict(TypedDict):
    earliest: NotRequired[RFC3339DateTime]
    latest: NotRequired[RFC3339DateTime]
    total_records: NotRequired[int]
    symbols: NotRequired[int]
    resolution: NotRequired[str | None]
    lag: NotRequired[str | None]
    completeness: NotRequired[float]
