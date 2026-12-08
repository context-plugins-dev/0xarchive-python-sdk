from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .coverage_response import CoverageResponse, CoverageResponseDict
from .response_meta0_xarchive_system_api import ResponseMeta0XarchiveSystemApi, ResponseMeta0XarchiveSystemApiDict


class Version202610010XarchiveSystemApi(SdkBaseModel):
    """With ``0xArchive-Version: 2026-10-01``: the standard envelope, with the route's own object under ``data``."""

    success: Literal[True] = True
    data: CoverageResponse
    """Overall coverage response"""

    meta: ResponseMeta0XarchiveSystemApi
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class Version202610010XarchiveSystemApiDict(TypedDict):
    success: Literal[True]
    data: CoverageResponseDict
    meta: ResponseMeta0XarchiveSystemApiDict
