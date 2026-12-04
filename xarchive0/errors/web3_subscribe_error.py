from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.v1_web3_subscribe402_error_web3_subscribe import V1Web3Subscribe402ErrorWeb3Subscribe
from ..models.web3_error_response import Web3ErrorResponse

Web3SubscribeErrorBody: TypeAlias = V1Web3Subscribe402ErrorWeb3Subscribe | Web3ErrorResponse | Error | RawError


@dataclass(frozen=True, slots=True)
class _Web3SubscribeError:
    def map(self, status_code: int, content: bytes) -> Web3SubscribeErrorBody:
        match status_code:
            case 402:
                return decode_json[V1Web3Subscribe402ErrorWeb3Subscribe](content)
            case 403:
                return decode_json[Web3ErrorResponse](content)
            case 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


web3_subscribe_error_mapper: Final[ErrorMapper[Web3SubscribeErrorBody]] = _Web3SubscribeError()
