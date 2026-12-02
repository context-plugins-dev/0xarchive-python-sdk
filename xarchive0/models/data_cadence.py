from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataCadence(SdkBaseModel):
    """Empirical data cadence measurement based on last 7 days of data"""

    median_interval_seconds: float
    """Median interval between consecutive records in seconds"""

    p95_interval_seconds: float
    """95th percentile interval between consecutive records in seconds"""

    sample_count: int
    """Number of intervals sampled for this measurement"""


class DataCadenceDict(TypedDict):
    median_interval_seconds: float
    p95_interval_seconds: float
    sample_count: int
