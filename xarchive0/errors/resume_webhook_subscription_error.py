from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ResumeWebhookSubscriptionErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ResumeWebhookSubscriptionError:
    def map(self, status_code: int, content: bytes) -> ResumeWebhookSubscriptionErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


resume_webhook_subscription_error_mapper: Final[
    ErrorMapper[ResumeWebhookSubscriptionErrorBody]
] = _ResumeWebhookSubscriptionError()
