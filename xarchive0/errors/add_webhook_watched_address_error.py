from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

AddWebhookWatchedAddressErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _AddWebhookWatchedAddressError:
    def map(self, status_code: int, content: bytes) -> AddWebhookWatchedAddressErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


add_webhook_watched_address_error_mapper: Final[
    ErrorMapper[AddWebhookWatchedAddressErrorBody]
] = _AddWebhookWatchedAddressError()
