from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class DataTypeFreshness(SdkBaseModel):
    """Freshness information for a single data type"""

    last_updated: OptionalNullable[RFC3339DateTime] = UNSET
    """When this data type was last updated for the coin"""

    lag_ms: OptionalNullable[int] = UNSET
    """Current lag in milliseconds between now and last update"""


class DataTypeFreshnessDict(TypedDict):
    last_updated: NotRequired[RFC3339DateTime | None]
    lag_ms: NotRequired[int | None]
