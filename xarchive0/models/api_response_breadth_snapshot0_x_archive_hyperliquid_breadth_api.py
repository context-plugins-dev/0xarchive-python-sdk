from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .breadth_snapshot0_x_archive_hyperliquid_breadth_api import (
    BreadthSnapshot0XArchiveHyperliquidBreadthApi,
    BreadthSnapshot0XArchiveHyperliquidBreadthApiDict,
)
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[BreadthSnapshot0XArchiveHyperliquidBreadthApi] = UNSET
    """Aggregate percentage of eligible Hyperliquid core perpetual or HIP-3 instruments trading above their current
    UTC-session VWAP. The same validated snapshot shape is used for both families; per-symbol VWAPs are not served."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApiDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[BreadthSnapshot0XArchiveHyperliquidBreadthApiDict]
    meta: NotRequired[ResponseMetaDict]
