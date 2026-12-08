from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

Web3SignupErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _Web3SignupError:
    def map(self, status_code: int, content: bytes) -> Web3SignupErrorBody:
        match status_code:
            case 410:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


web3_signup_error_mapper: Final[ErrorMapper[Web3SignupErrorBody]] = _Web3SignupError()
