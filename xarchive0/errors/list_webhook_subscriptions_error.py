from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListWebhookSubscriptionsErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListWebhookSubscriptionsError:
    def map(self, status_code: int, content: bytes) -> ListWebhookSubscriptionsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_webhook_subscriptions_error_mapper: Final[
    ErrorMapper[ListWebhookSubscriptionsErrorBody]
] = _ListWebhookSubscriptionsError()
