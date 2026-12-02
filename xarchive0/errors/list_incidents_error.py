from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListIncidentsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListIncidentsError:
    def map(self, status_code: int, content: bytes) -> ListIncidentsErrorBody:
        match status_code:
            case 401:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_incidents_error_mapper: Final[ErrorMapper[ListIncidentsErrorBody]] = _ListIncidentsError()
