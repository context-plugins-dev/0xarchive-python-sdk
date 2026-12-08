from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListHip3InstrumentsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListHip3InstrumentsError:
    def map(self, status_code: int, content: bytes) -> ListHip3InstrumentsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_hip3_instruments_error_mapper: Final[ErrorMapper[ListHip3InstrumentsErrorBody]] = _ListHip3InstrumentsError()
