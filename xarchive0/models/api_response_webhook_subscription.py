from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_subscription import WebhookSubscription, WebhookSubscriptionDict


class ApiResponseWebhookSubscription(SdkBaseModel):
    """API response containing one webhook subscription."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookSubscription] = UNSET
    """A rule: one event type, one configuration, delivered to one endpoint."""


class ApiResponseWebhookSubscriptionDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookSubscriptionDict]
