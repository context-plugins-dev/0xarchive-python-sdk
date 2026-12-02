from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHyperliquidL4DiffsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidL4DiffsError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidL4DiffsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_l4_diffs_error_mapper: Final[
    ErrorMapper[GetHyperliquidL4DiffsErrorBody]
] = _GetHyperliquidL4DiffsError()
