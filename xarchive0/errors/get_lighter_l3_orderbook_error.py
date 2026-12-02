from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetLighterL3OrderbookErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetLighterL3OrderbookError:
    def map(self, status_code: int, content: bytes) -> GetLighterL3OrderbookErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_lighter_l3_orderbook_error_mapper: Final[
    ErrorMapper[GetLighterL3OrderbookErrorBody]
] = _GetLighterL3OrderbookError()
