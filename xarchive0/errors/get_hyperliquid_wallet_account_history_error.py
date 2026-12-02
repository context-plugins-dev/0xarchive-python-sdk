from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetHyperliquidWalletAccountHistoryErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidWalletAccountHistoryError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidWalletAccountHistoryErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_wallet_account_history_error_mapper: Final[
    ErrorMapper[GetHyperliquidWalletAccountHistoryErrorBody]
] = _GetHyperliquidWalletAccountHistoryError()
