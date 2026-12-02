from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetExchangeCoverageErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetExchangeCoverageError:
    def map(self, status_code: int, content: bytes) -> GetExchangeCoverageErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_exchange_coverage_error_mapper: Final[ErrorMapper[GetExchangeCoverageErrorBody]] = _GetExchangeCoverageError()
