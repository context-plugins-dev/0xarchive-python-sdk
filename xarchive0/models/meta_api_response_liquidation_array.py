from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class MetaApiResponseLiquidationArray(SdkBaseModel):
    count: Optional[int] = UNSET
    """Number of records returned"""

    next_cursor: OptionalNullable[str] = UNSET
    """Cursor for pagination (format: timestamp_tradeId)"""


class MetaApiResponseLiquidationArrayDict(TypedDict):
    count: NotRequired[int]
    next_cursor: NotRequired[str | None]
