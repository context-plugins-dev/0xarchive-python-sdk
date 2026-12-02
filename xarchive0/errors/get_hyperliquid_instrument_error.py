from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHyperliquidInstrumentErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidInstrumentError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidInstrumentErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_instrument_error_mapper: Final[
    ErrorMapper[GetHyperliquidInstrumentErrorBody]
] = _GetHyperliquidInstrumentError()
