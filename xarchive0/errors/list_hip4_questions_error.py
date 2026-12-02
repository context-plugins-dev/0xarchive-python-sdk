from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListHip4QuestionsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListHip4QuestionsError:
    def map(self, status_code: int, content: bytes) -> ListHip4QuestionsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_hip4_questions_error_mapper: Final[ErrorMapper[ListHip4QuestionsErrorBody]] = _ListHip4QuestionsError()
