from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHip3LiquidationVolumeErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHip3LiquidationVolumeError:
    def map(self, status_code: int, content: bytes) -> GetHip3LiquidationVolumeErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hip3_liquidation_volume_error_mapper: Final[
    ErrorMapper[GetHip3LiquidationVolumeErrorBody]
] = _GetHip3LiquidationVolumeError()
