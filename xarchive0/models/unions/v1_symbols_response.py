from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..symbols_envelope import SymbolsEnvelope, SymbolsEnvelopeDict
from ..symbols_response import SymbolsResponse, SymbolsResponseDict

V1SymbolsResponse: TypeAlias = Annotated[SymbolsResponse | SymbolsEnvelope | Unknown, Field(union_mode="left_to_right")]

V1SymbolsResponseDict: TypeAlias = SymbolsResponseDict | SymbolsEnvelopeDict
