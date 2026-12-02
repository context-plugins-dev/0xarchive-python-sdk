from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Meta0XArchiveLighterTradesApi(SdkBaseModel):
    count: Optional[int] = UNSET
    """Number of records returned"""

    next_cursor: OptionalNullable[str] = UNSET
    """Cursor for pagination. Use this value as the ``cursor`` parameter to fetch the next page. History endpoint
    only."""

    request_id: Optional[UUID] = UNSET
    """Unique request ID for support"""

    finalized_through: Optional[RFC3339DateTime] = UNSET
    """Timestamp through which canonical (bucket-reconciled) data is available."""

    requested_end: OptionalNullable[RFC3339DateTime] = UNSET
    """The ``end`` the caller requested, echoed when it was clamped. History endpoint only."""

    clamped_to: OptionalNullable[RFC3339DateTime] = UNSET
    """Effective end after clamping to ``finalized_through``. History endpoint only."""

    preliminary_row_count: OptionalNullable[int] = UNSET
    """Number of preliminary (``source: "ws"``) rows in this response. ``/recent`` endpoint only."""


class Meta0XArchiveLighterTradesApiDict(TypedDict):
    count: NotRequired[int]
    next_cursor: NotRequired[str | None]
    request_id: NotRequired[UUID]
    finalized_through: NotRequired[RFC3339DateTime]
    requested_end: NotRequired[RFC3339DateTime | None]
    clamped_to: NotRequired[RFC3339DateTime | None]
    preliminary_row_count: NotRequired[int | None]
