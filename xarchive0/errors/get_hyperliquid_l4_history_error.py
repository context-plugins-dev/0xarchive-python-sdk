from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHyperliquidL4HistoryErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidL4HistoryError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidL4HistoryErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_l4_history_error_mapper: Final[
    ErrorMapper[GetHyperliquidL4HistoryErrorBody]
] = _GetHyperliquidL4HistoryError()
