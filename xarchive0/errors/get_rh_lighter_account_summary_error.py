from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetRhLighterAccountSummaryErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetRhLighterAccountSummaryError:
    def map(self, status_code: int, content: bytes) -> GetRhLighterAccountSummaryErrorBody:
        match status_code:
            case 400 | 401 | 429 | 503:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_rh_lighter_account_summary_error_mapper: Final[
    ErrorMapper[GetRhLighterAccountSummaryErrorBody]
] = _GetRhLighterAccountSummaryError()
