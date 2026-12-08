from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .status_response import StatusResponse, StatusResponseDict


class Version20261001(SdkBaseModel):
    """With ``0xArchive-Version: 2026-10-01``: the standard envelope, with the route's own object under ``data``."""

    success: Literal[True] = True
    data: StatusResponse
    """Overall system status"""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class Version20261001Dict(TypedDict):
    success: Literal[True]
    data: StatusResponseDict
    meta: ResponseMetaDict
