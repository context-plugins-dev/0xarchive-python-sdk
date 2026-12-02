from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .symbol_entry import SymbolEntry, SymbolEntryDict


class SymbolsResponse(SdkBaseModel):
    """Public symbol universe response."""

    symbols: list[SymbolEntry]


class SymbolsResponseDict(TypedDict):
    symbols: list[SymbolEntryDict]
