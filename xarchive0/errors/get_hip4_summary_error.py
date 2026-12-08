from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip4SummaryErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip4SummaryError:
    def map(self, status_code: int, content: bytes) -> GetHip4SummaryErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip4_summary_error_mapper: Final[ErrorMapper[GetHip4SummaryErrorBody]] = _GetHip4SummaryError()
