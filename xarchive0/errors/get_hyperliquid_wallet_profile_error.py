from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidWalletProfileErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidWalletProfileError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidWalletProfileErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_wallet_profile_error_mapper: Final[
    ErrorMapper[GetHyperliquidWalletProfileErrorBody]
] = _GetHyperliquidWalletProfileError()
