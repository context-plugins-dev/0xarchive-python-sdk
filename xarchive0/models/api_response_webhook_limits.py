from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_limits import WebhookLimits, WebhookLimitsDict


class ApiResponseWebhookLimits(SdkBaseModel):
    """API response containing webhook plan limits and current usage."""

    success: bool
    data: WebhookLimits
    """What this plan allows and what is in use, in one call. Every number is read from the same place the caps are
    enforced from, so a refusal and this report cannot disagree."""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWebhookLimitsDict(TypedDict):
    success: bool
    data: WebhookLimitsDict
    meta: ResponseMetaDict
