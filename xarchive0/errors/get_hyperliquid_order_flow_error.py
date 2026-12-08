from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidOrderFlowErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidOrderFlowError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidOrderFlowErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_order_flow_error_mapper: Final[
    ErrorMapper[GetHyperliquidOrderFlowErrorBody]
] = _GetHyperliquidOrderFlowError()
