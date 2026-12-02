from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHip3BreadthAboveVwapCurrentErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3BreadthAboveVwapCurrentError:
    def map(self, status_code: int, content: bytes) -> GetHip3BreadthAboveVwapCurrentErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hip3_breadth_above_vwap_current_error_mapper: Final[
    ErrorMapper[GetHip3BreadthAboveVwapCurrentErrorBody]
] = _GetHip3BreadthAboveVwapCurrentError()
