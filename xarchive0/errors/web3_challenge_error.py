from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

Web3ChallengeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _Web3ChallengeError:
    def map(self, status_code: int, content: bytes) -> Web3ChallengeErrorBody:
        match status_code:
            case 400 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


web3_challenge_error_mapper: Final[ErrorMapper[Web3ChallengeErrorBody]] = _Web3ChallengeError()
