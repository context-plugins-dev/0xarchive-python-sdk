from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListLighterInstrumentsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListLighterInstrumentsError:
    def map(self, status_code: int, content: bytes) -> ListLighterInstrumentsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_lighter_instruments_error_mapper: Final[
    ErrorMapper[ListLighterInstrumentsErrorBody]
] = _ListLighterInstrumentsError()
