from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CoverageGap(SdkBaseModel):
    """A gap in data coverage"""

    start: RFC3339DateTime
    """Start of gap (last data before gap)"""

    end: RFC3339DateTime
    """End of gap (first data after gap)"""

    duration_minutes: int
    """Gap duration in minutes"""


class CoverageGapDict(TypedDict):
    start: RFC3339DateTime
    end: RFC3339DateTime
    duration_minutes: int
