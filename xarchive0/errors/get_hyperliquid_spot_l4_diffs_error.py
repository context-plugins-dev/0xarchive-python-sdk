from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetHyperliquidSpotL4DiffsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetHyperliquidSpotL4DiffsError:
    def map(self, status_code: int, content: bytes) -> GetHyperliquidSpotL4DiffsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_hyperliquid_spot_l4_diffs_error_mapper: Final[
    ErrorMapper[GetHyperliquidSpotL4DiffsErrorBody]
] = _GetHyperliquidSpotL4DiffsError()
