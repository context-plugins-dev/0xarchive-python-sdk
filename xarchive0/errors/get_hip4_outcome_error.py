from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip4OutcomeErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip4OutcomeError:
    def map(self, status_code: int, content: bytes) -> GetHip4OutcomeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip4_outcome_error_mapper: Final[ErrorMapper[GetHip4OutcomeErrorBody]] = _GetHip4OutcomeError()
