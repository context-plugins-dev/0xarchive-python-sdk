from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListSymbolsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListSymbolsError:
    def map(self, status_code: int, content: bytes) -> ListSymbolsErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_symbols_error_mapper: Final[ErrorMapper[ListSymbolsErrorBody]] = _ListSymbolsError()
