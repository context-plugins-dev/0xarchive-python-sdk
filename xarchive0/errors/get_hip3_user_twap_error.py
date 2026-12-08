from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip3UserTwapErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3UserTwapError:
    def map(self, status_code: int, content: bytes) -> GetHip3UserTwapErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip3_user_twap_error_mapper: Final[ErrorMapper[GetHip3UserTwapErrorBody]] = _GetHip3UserTwapError()
