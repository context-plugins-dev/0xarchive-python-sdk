from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.web3_error_response import Web3ErrorResponse

Web3VerifyErrorBody: TypeAlias = Error | Web3ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _Web3VerifyError:
    def map(self, status_code: int, content: bytes) -> Web3VerifyErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case 403:
                return decode_json[Web3ErrorResponse](content)
            case _:
                return RawError(status_code, content)


web3_verify_error_mapper: Final[ErrorMapper[Web3VerifyErrorBody]] = _Web3VerifyError()
