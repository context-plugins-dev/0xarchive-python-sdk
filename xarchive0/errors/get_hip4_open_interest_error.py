from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHip4OpenInterestErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHip4OpenInterestError:
    def map(self, status_code: int, content: bytes) -> GetHip4OpenInterestErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hip4_open_interest_error_mapper: Final[ErrorMapper[GetHip4OpenInterestErrorBody]] = _GetHip4OpenInterestError()
