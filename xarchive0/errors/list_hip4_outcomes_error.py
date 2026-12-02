from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListHip4OutcomesErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListHip4OutcomesError:
    def map(self, status_code: int, content: bytes) -> ListHip4OutcomesErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_hip4_outcomes_error_mapper: Final[ErrorMapper[ListHip4OutcomesErrorBody]] = _ListHip4OutcomesError()
