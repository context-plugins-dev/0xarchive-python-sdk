from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_delivery import WebhookDelivery, WebhookDeliveryDict


class ApiResponseWebhookDeliveryArray(SdkBaseModel):
    """API response containing an endpoint's delivery log."""

    success: bool
    data: list[WebhookDelivery]
    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWebhookDeliveryArrayDict(TypedDict):
    success: bool
    data: list[WebhookDeliveryDict]
    meta: ResponseMetaDict
