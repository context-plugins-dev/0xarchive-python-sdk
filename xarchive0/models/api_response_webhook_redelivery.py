from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_redelivery import WebhookRedelivery, WebhookRedeliveryDict


class ApiResponseWebhookRedelivery(SdkBaseModel):
    """API response containing a delivery queued for another attempt."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookRedelivery] = UNSET
    """A past delivery queued for another attempt. The identifiers are unchanged, because the delivery is re-queued in
    place."""

    note: Optional[str] = UNSET
    """What the repeat delivery rewrites on the delivery record, and what it does not."""


class ApiResponseWebhookRedeliveryDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookRedeliveryDict]
    note: NotRequired[str]
