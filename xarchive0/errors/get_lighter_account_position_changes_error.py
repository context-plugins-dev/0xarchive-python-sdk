from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetLighterAccountPositionChangesErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetLighterAccountPositionChangesError:
    def map(self, status_code: int, content: bytes) -> GetLighterAccountPositionChangesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_lighter_account_position_changes_error_mapper: Final[
    ErrorMapper[GetLighterAccountPositionChangesErrorBody]
] = _GetLighterAccountPositionChangesError()
