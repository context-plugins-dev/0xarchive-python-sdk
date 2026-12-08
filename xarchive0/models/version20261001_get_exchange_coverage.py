from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exchange_coverage_response import ExchangeCoverageResponse, ExchangeCoverageResponseDict
from .response_meta import ResponseMeta, ResponseMetaDict


class Version20261001GetExchangeCoverage(SdkBaseModel):
    """With ``0xArchive-Version: 2026-10-01``: the standard envelope, with the route's own object under ``data``."""

    success: Literal[True] = True
    data: ExchangeCoverageResponse
    """Coverage for a single exchange"""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class Version20261001GetExchangeCoverageDict(TypedDict):
    success: Literal[True]
    data: ExchangeCoverageResponseDict
    meta: ResponseMetaDict
