from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidUserTwapErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidUserTwapError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidUserTwapErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_user_twap_error_mapper: Final[
    ErrorMapper[GetHyperliquidUserTwapErrorBody]
] = _GetHyperliquidUserTwapError()
