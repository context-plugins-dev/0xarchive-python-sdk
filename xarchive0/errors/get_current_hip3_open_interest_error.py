from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCurrentHip3OpenInterestErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCurrentHip3OpenInterestError:
    def map(self, status_code: int, content: bytes) -> GetCurrentHip3OpenInterestErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_current_hip3_open_interest_error_mapper: Final[
    ErrorMapper[GetCurrentHip3OpenInterestErrorBody]
] = _GetCurrentHip3OpenInterestError()
