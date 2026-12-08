from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidTradesErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidTradesError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidTradesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_trades_error_mapper: Final[ErrorMapper[GetHyperliquidTradesErrorBody]] = _GetHyperliquidTradesError()
