from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHip3FundingHistoryErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3FundingHistoryError:
    def map(self, status_code: int, content: bytes) -> GetHip3FundingHistoryErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hip3_funding_history_error_mapper: Final[
    ErrorMapper[GetHip3FundingHistoryErrorBody]
] = _GetHip3FundingHistoryError()
