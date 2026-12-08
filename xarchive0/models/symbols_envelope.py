from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta0_xarchive_system_api import ResponseMeta0XarchiveSystemApi, ResponseMeta0XarchiveSystemApiDict
from .symbol_entry import SymbolEntry, SymbolEntryDict


class SymbolsEnvelope(SdkBaseModel):
    """``/v1/symbols`` with ``0xArchive-Version: 2026-10-01``: the standard envelope, with the symbol entries under
    ``data`` and their number in ``meta.count``."""

    success: Literal[True] = True
    data: list[SymbolEntry]
    meta: ResponseMeta0XarchiveSystemApi
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class SymbolsEnvelopeDict(TypedDict):
    success: Literal[True]
    data: list[SymbolEntryDict]
    meta: ResponseMeta0XarchiveSystemApiDict
