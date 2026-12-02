from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetLighterAccountPositionsHistoryErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetLighterAccountPositionsHistoryError:
    def map(self, status_code: int, content: bytes) -> GetLighterAccountPositionsHistoryErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_lighter_account_positions_history_error_mapper: Final[
    ErrorMapper[GetLighterAccountPositionsHistoryErrorBody]
] = _GetLighterAccountPositionsHistoryError()
