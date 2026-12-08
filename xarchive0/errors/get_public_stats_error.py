from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetPublicStatsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetPublicStatsError:
    def map(self, status_code: int, content: bytes) -> GetPublicStatsErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_public_stats_error_mapper: Final[ErrorMapper[GetPublicStatsErrorBody]] = _GetPublicStatsError()
