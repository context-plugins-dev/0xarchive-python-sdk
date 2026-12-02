from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListHip4InstrumentsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListHip4InstrumentsError:
    def map(self, status_code: int, content: bytes) -> ListHip4InstrumentsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_hip4_instruments_error_mapper: Final[ErrorMapper[ListHip4InstrumentsErrorBody]] = _ListHip4InstrumentsError()
