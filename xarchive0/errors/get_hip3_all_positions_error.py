from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip3AllPositionsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3AllPositionsError:
    def map(self, status_code: int, content: bytes) -> GetHip3AllPositionsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip3_all_positions_error_mapper: Final[ErrorMapper[GetHip3AllPositionsErrorBody]] = _GetHip3AllPositionsError()
