from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ClassifyHyperliquidWalletsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ClassifyHyperliquidWalletsError:
    def map(self, status_code: int, content: bytes) -> ClassifyHyperliquidWalletsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


classify_hyperliquid_wallets_error_mapper: Final[
    ErrorMapper[ClassifyHyperliquidWalletsErrorBody]
] = _ClassifyHyperliquidWalletsError()
