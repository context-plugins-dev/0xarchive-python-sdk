from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidSpotL4OrderbookErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidSpotL4OrderbookError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidSpotL4OrderbookErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_spot_l4_orderbook_error_mapper: Final[
    ErrorMapper[GetHyperliquidSpotL4OrderbookErrorBody]
] = _GetHyperliquidSpotL4OrderbookError()
