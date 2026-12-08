from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip3OracleDiscoveryBoundsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3OracleDiscoveryBoundsError:
    def map(self, status_code: int, content: bytes) -> GetHip3OracleDiscoveryBoundsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip3_oracle_discovery_bounds_error_mapper: Final[
    ErrorMapper[GetHip3OracleDiscoveryBoundsErrorBody]
] = _GetHip3OracleDiscoveryBoundsError()
