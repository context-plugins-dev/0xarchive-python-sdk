from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_watched_address import WebhookWatchedAddress, WebhookWatchedAddressDict


class ApiResponseWebhookWatchedAddressArray(SdkBaseModel):
    """API response containing your watched wallet addresses."""

    success: bool
    data: list[WebhookWatchedAddress]
    limit: Optional[int] = UNSET
    """Watched wallets this plan allows."""

    meta: ResponseMeta
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWebhookWatchedAddressArrayDict(TypedDict):
    success: bool
    data: list[WebhookWatchedAddressDict]
    limit: NotRequired[int]
    meta: ResponseMetaDict
