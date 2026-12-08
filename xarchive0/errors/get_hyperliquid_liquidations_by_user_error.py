from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidLiquidationsByUserErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidLiquidationsByUserError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidLiquidationsByUserErrorBody:
        match status_code:
            case 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_liquidations_by_user_error_mapper: Final[
    ErrorMapper[GetHyperliquidLiquidationsByUserErrorBody]
] = _GetHyperliquidLiquidationsByUserError()
