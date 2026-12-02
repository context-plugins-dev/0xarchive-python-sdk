from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_endpoint import WebhookEndpoint, WebhookEndpointDict


class ApiResponseWebhookEndpointArray(SdkBaseModel):
    """API response containing your webhook delivery endpoints."""

    success: bool
    data: list[WebhookEndpoint]
    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWebhookEndpointArrayDict(TypedDict):
    success: bool
    data: list[WebhookEndpointDict]
    meta: ResponseMetaDict
