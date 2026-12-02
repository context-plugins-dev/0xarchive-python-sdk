from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_subscription import WebhookSubscription, WebhookSubscriptionDict


class ApiResponseWebhookSubscriptionArray(SdkBaseModel):
    """API response containing your webhook subscriptions."""

    success: bool
    data: list[WebhookSubscription]
    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWebhookSubscriptionArrayDict(TypedDict):
    success: bool
    data: list[WebhookSubscriptionDict]
    meta: ResponseMetaDict
