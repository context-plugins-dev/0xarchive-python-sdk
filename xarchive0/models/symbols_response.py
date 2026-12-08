from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .meta import Meta, MetaDict
from .symbol_entry import SymbolEntry, SymbolEntryDict


class SymbolsResponse(SdkBaseModel):
    """``/v1/symbols`` without ``0xArchive-Version``: the symbol entries under ``symbols``, with ``success`` and
    ``meta.request_id``. With ``0xArchive-Version: 2026-10-01`` see ``SymbolsEnvelope``."""

    success: Literal[True] = True
    symbols: list[SymbolEntry]
    meta: Meta


class SymbolsResponseDict(TypedDict):
    success: Literal[True]
    symbols: list[SymbolEntryDict]
    meta: MetaDict
