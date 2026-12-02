from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_watched_address import WebhookWatchedAddress, WebhookWatchedAddressDict


class ApiResponseWebhookWatchedAddress(SdkBaseModel):
    """API response containing one watched wallet address."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookWatchedAddress] = UNSET
    """A wallet on your watched list. Address scoped event types report only on these."""

    limit: Optional[int] = UNSET
    """Watched wallets this plan allows."""


class ApiResponseWebhookWatchedAddressDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookWatchedAddressDict]
    limit: NotRequired[int]
