from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetPublicCoverageStatusErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetPublicCoverageStatusError:
    def map(self, status_code: int, content: bytes) -> GetPublicCoverageStatusErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_public_coverage_status_error_mapper: Final[
    ErrorMapper[GetPublicCoverageStatusErrorBody]
] = _GetPublicCoverageStatusError()
