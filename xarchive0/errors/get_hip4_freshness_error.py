from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip4FreshnessErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip4FreshnessError:
    def map(self, status_code: int, content: bytes) -> GetHip4FreshnessErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip4_freshness_error_mapper: Final[ErrorMapper[GetHip4FreshnessErrorBody]] = _GetHip4FreshnessError()
