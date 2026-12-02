from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetLighterAccountsByL1ErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetLighterAccountsByL1Error:
    def map(self, status_code: int, content: bytes) -> GetLighterAccountsByL1ErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_lighter_accounts_by_l1_error_mapper: Final[
    ErrorMapper[GetLighterAccountsByL1ErrorBody]
] = _GetLighterAccountsByL1Error()
