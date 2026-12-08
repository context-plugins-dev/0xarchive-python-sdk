from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListHyperliquidInstrumentsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListHyperliquidInstrumentsError:
    def map(self, status_code: int, content: bytes) -> ListHyperliquidInstrumentsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_hyperliquid_instruments_error_mapper: Final[
    ErrorMapper[ListHyperliquidInstrumentsErrorBody]
] = _ListHyperliquidInstrumentsError()
