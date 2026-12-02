from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHip3LiquidationLevelsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3LiquidationLevelsError:
    def map(self, status_code: int, content: bytes) -> GetHip3LiquidationLevelsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hip3_liquidation_levels_error_mapper: Final[
    ErrorMapper[GetHip3LiquidationLevelsErrorBody]
] = _GetHip3LiquidationLevelsError()
