from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Meta10XArchiveLighterLiquidationsApi(SdkBaseModel):
    count: Optional[int] = UNSET
    """Number of records returned"""

    next_cursor: OptionalNullable[str] = UNSET
    """Cursor for pagination (format: timestamp_tradeId)"""

    request_id: Optional[UUID] = UNSET
    """Unique request ID for support"""


class Meta10XArchiveLighterLiquidationsApiDict(TypedDict):
    count: NotRequired[int]
    next_cursor: NotRequired[str | None]
    request_id: NotRequired[UUID]
