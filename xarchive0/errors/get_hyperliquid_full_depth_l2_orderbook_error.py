from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidFullDepthL2OrderbookErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidFullDepthL2OrderbookError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidFullDepthL2OrderbookErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_full_depth_l2_orderbook_error_mapper: Final[
    ErrorMapper[GetHyperliquidFullDepthL2OrderbookErrorBody]
] = _GetHyperliquidFullDepthL2OrderbookError()
