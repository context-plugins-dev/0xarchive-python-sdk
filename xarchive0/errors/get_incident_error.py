from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetIncidentErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetIncidentError:
    def map(self, status_code: int, content: bytes) -> GetIncidentErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_incident_error_mapper: Final[ErrorMapper[GetIncidentErrorBody]] = _GetIncidentError()
