from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetDataQualityStatusErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetDataQualityStatusError:
    def map(self, status_code: int, content: bytes) -> GetDataQualityStatusErrorBody:
        match status_code:
            case 401:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_data_quality_status_error_mapper: Final[ErrorMapper[GetDataQualityStatusErrorBody]] = _GetDataQualityStatusError()
