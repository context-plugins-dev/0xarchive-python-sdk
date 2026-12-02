from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

DeleteWebhookEndpointErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _DeleteWebhookEndpointError:
    def map(self, status_code: int, content: bytes) -> DeleteWebhookEndpointErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


delete_webhook_endpoint_error_mapper: Final[ErrorMapper[DeleteWebhookEndpointErrorBody]] = _DeleteWebhookEndpointError()
