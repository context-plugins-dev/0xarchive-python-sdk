from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

DryRunWebhookSubscriptionErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _DryRunWebhookSubscriptionError:
    def map(self, status_code: int, content: bytes) -> DryRunWebhookSubscriptionErrorBody:
        match status_code:
            case 400 | 401 | 429 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


dry_run_webhook_subscription_error_mapper: Final[
    ErrorMapper[DryRunWebhookSubscriptionErrorBody]
] = _DryRunWebhookSubscriptionError()
