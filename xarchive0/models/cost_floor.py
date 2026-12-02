from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostFloor(SdkBaseModel):
    """The smallest occurrence this type reports at all, below which nothing is detected. Null when the type has no
    floor."""

    metric: str
    """Metric the floor applies to."""

    min: float
    """Lowest value still reported."""

    unit: Optional[str] = UNSET
    """Unit of ``min`` when it is not the metric's own unit."""

    note: Optional[str] = UNSET
    """How the floor applies, when it needs saying."""


class CostFloorDict(TypedDict):
    metric: str
    min: float
    unit: NotRequired[str]
    note: NotRequired[str]
