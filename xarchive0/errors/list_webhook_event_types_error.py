from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

ListWebhookEventTypesErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _ListWebhookEventTypesError:
    def map(self, status_code: int, content: bytes) -> ListWebhookEventTypesErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


list_webhook_event_types_error_mapper: Final[
    ErrorMapper[ListWebhookEventTypesErrorBody]
] = _ListWebhookEventTypesError()
