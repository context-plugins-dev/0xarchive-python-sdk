from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

Web3ListKeysErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _Web3ListKeysError:
    def map(self, status_code: int, content: bytes) -> Web3ListKeysErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


web3_list_keys_error_mapper: Final[ErrorMapper[Web3ListKeysErrorBody]] = _Web3ListKeysError()
