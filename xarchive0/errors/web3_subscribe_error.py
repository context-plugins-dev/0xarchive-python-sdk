from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.v1_web3_subscribe402_error_web3_subscribe import V1Web3Subscribe402ErrorWeb3Subscribe

Web3SubscribeErrorBody: TypeAlias = V1Web3Subscribe402ErrorWeb3Subscribe | ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _Web3SubscribeError:
    def map(self, status_code: int, content: bytes) -> Web3SubscribeErrorBody:
        match status_code:
            case 402:
                return decode_json[V1Web3Subscribe402ErrorWeb3Subscribe](content)
            case 403 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


web3_subscribe_error_mapper: Final[ErrorMapper[Web3SubscribeErrorBody]] = _Web3SubscribeError()
