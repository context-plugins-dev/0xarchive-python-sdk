from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

RotateWebhookEndpointSecretErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _RotateWebhookEndpointSecretError:
    def map(self, status_code: int, content: bytes) -> RotateWebhookEndpointSecretErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


rotate_webhook_endpoint_secret_error_mapper: Final[
    ErrorMapper[RotateWebhookEndpointSecretErrorBody]
] = _RotateWebhookEndpointSecretError()
