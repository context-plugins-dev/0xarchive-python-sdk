from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_delivery_queued import WebhookDeliveryQueued, WebhookDeliveryQueuedDict


class ApiResponseWebhookDeliveryQueued(SdkBaseModel):
    """API response containing a newly queued delivery."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookDeliveryQueued] = UNSET
    """A delivery that has just been queued."""


class ApiResponseWebhookDeliveryQueuedDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookDeliveryQueuedDict]
