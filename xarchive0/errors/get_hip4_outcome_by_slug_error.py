from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHip4OutcomeBySlugErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHip4OutcomeBySlugError:
    def map(self, status_code: int, content: bytes) -> GetHip4OutcomeBySlugErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hip4_outcome_by_slug_error_mapper: Final[ErrorMapper[GetHip4OutcomeBySlugErrorBody]] = _GetHip4OutcomeBySlugError()
