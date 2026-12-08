from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.venue_response_meta import VenueResponseMetaOrStr


class ResponseMeta0XarchiveSystemApi(SdkBaseModel):
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""

    count: Optional[int] = UNSET
    """Number of records returned"""

    has_more: Optional[bool] = UNSET
    """Cursor-paged routes: whether another page follows. ``next_cursor`` is present exactly when this is ``true``. A
    final page can be empty when the previous page was exactly full; ``has_more`` is ``false`` on it."""

    next_cursor: Optional[str] = UNSET
    """Opaque cursor for the next page, present exactly when ``has_more`` is ``true``. Pass it back unchanged as
    ``cursor`` with the same filters. Do not parse or construct it."""

    request_id: UUID
    """Unique request ID for support"""

    symbol: Optional[str] = UNSET
    """Per-symbol routes: the canonical public symbol the response describes (for example ``BTC``, ``xyz:TSLA``,
    ``HYPE-USDC``, ``#0``)."""

    venue: Optional[VenueResponseMetaOrStr] = UNSET
    """Per-symbol routes: the venue the response describes."""

    coverage_from: Optional[RFC3339DateTime] = UNSET
    """Earliest coverage for the requested symbol and data type. Present only when the requested window ends before
    coverage begins."""

    notice: Optional[str] = UNSET
    """Human-readable advisory about the response. Used when the requested window ends before coverage begins for the
    symbol, and on CVD responses that are one page of several; may carry other advisories in future."""

    finalized_through: Optional[RFC3339DateTime] = UNSET
    """Two-tier datasets (Lighter trades): data at or before this instant is final; later data is preliminary."""

    requested_end: OptionalNullable[RFC3339DateTime] = UNSET
    """The ``end`` the request asked for, echoed when it was clamped to ``finalized_through``."""

    clamped_to: OptionalNullable[RFC3339DateTime] = UNSET
    """The boundary the request's ``end`` was clamped to, when clamping occurred."""

    preliminary_row_count: OptionalNullable[int] = UNSET
    """Number of preliminary rows in this response, on routes that intentionally serve preliminary data (Lighter
    ``/recent``, trade intent)."""

    built_through: Optional[RFC3339DateTime] = UNSET
    """Trade intent: how far the series is built. A second without a record had no trades up to this instant; after it
    nothing is known yet."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """Positioning: the 5-minute close the records describe, equal to each record's ``window_end``."""


class ResponseMeta0XarchiveSystemApiDict(TypedDict):
    count: NotRequired[int]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str]
    request_id: UUID
    symbol: NotRequired[str]
    venue: NotRequired[VenueResponseMetaOrStr]
    coverage_from: NotRequired[RFC3339DateTime]
    notice: NotRequired[str]
    finalized_through: NotRequired[RFC3339DateTime]
    requested_end: NotRequired[RFC3339DateTime | None]
    clamped_to: NotRequired[RFC3339DateTime | None]
    preliminary_row_count: NotRequired[int | None]
    built_through: NotRequired[RFC3339DateTime]
    as_of: NotRequired[RFC3339DateTime]
