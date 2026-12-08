from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip3OracleExternalPriceErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3OracleExternalPriceError:
    def map(self, status_code: int, content: bytes) -> GetHip3OracleExternalPriceErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip3_oracle_external_price_error_mapper: Final[
    ErrorMapper[GetHip3OracleExternalPriceErrorBody]
] = _GetHip3OracleExternalPriceError()
