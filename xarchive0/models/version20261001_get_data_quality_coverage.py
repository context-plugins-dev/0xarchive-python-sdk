from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .coverage_response import CoverageResponse, CoverageResponseDict
from .response_meta import ResponseMeta, ResponseMetaDict


class Version20261001GetDataQualityCoverage(SdkBaseModel):
    """With ``0xArchive-Version: 2026-10-01``: the standard envelope, with the route's own object under ``data``."""

    success: Literal[True] = True
    data: CoverageResponse
    """Overall coverage response"""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class Version20261001GetDataQualityCoverageDict(TypedDict):
    success: Literal[True]
    data: CoverageResponseDict
    meta: ResponseMetaDict
