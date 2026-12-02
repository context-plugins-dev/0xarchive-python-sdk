from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ApiMeta(SdkBaseModel):
    """Response metadata"""

    count: Optional[int] = UNSET
    """Number of records returned"""

    next_cursor: OptionalNullable[str] = UNSET
    """Cursor for pagination (timestamp). Use this value as the ``cursor`` parameter to fetch the next page of
    results."""

    request_id: Optional[UUID] = UNSET
    """Unique request ID for support"""

    coverage_from: Optional[RFC3339DateTime] = UNSET
    """Earliest coverage for the requested symbol and data type. Present only when the requested window ends before
    coverage begins."""

    notice: Optional[str] = UNSET
    """Human-readable advisory about the response. Currently used when the requested window ends before coverage begins
    for the symbol; may carry other advisories in future."""


class ApiMetaDict(TypedDict):
    count: NotRequired[int]
    next_cursor: NotRequired[str | None]
    request_id: NotRequired[UUID]
    coverage_from: NotRequired[RFC3339DateTime]
    notice: NotRequired[str]
