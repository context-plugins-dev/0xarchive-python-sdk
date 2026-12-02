from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.web3_error_response import Web3ErrorResponse

Web3SignupErrorBody: TypeAlias = Web3ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _Web3SignupError:
    def map(self, status_code: int, content: bytes) -> Web3SignupErrorBody:
        match status_code:
            case 410:
                return decode_json[Web3ErrorResponse](content)
            case _:
                return RawError(status_code, content)


web3_signup_error_mapper: Final[ErrorMapper[Web3SignupErrorBody]] = _Web3SignupError()
