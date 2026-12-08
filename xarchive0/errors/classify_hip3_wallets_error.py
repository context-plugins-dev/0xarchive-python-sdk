from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ClassifyHip3WalletsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ClassifyHip3WalletsError:
    def map(self, status_code: int, content: bytes) -> ClassifyHip3WalletsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


classify_hip3_wallets_error_mapper: Final[ErrorMapper[ClassifyHip3WalletsErrorBody]] = _ClassifyHip3WalletsError()
