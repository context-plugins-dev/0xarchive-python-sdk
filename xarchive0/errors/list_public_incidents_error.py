from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListPublicIncidentsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListPublicIncidentsError:
    def map(self, status_code: int, content: bytes) -> ListPublicIncidentsErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_public_incidents_error_mapper: Final[ErrorMapper[ListPublicIncidentsErrorBody]] = _ListPublicIncidentsError()
