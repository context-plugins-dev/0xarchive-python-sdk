from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ma_breadth_reading import MaBreadthReading, MaBreadthReadingDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseMaBreadthReading(SdkBaseModel):
    """API response containing the newest moving-average breadth reading."""

    success: Optional[bool] = UNSET
    data: Optional[MaBreadthReading] = UNSET
    """One moving-average breadth reading: the last reading of a bucket."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseMaBreadthReadingDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[MaBreadthReadingDict]
    meta: NotRequired[ResponseMetaDict]
