from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidLiquidationVolumeErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidLiquidationVolumeError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidLiquidationVolumeErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_liquidation_volume_error_mapper: Final[
    ErrorMapper[GetHyperliquidLiquidationVolumeErrorBody]
] = _GetHyperliquidLiquidationVolumeError()
