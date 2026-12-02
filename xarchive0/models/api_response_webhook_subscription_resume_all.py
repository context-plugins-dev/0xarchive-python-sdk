from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_resume_gap import WebhookResumeGap, WebhookResumeGapDict
from .webhook_subscription import WebhookSubscription, WebhookSubscriptionDict


class ApiResponseWebhookSubscriptionResumeAll(SdkBaseModel):
    """API response for resuming every paused subscription on the account."""

    success: Optional[bool] = UNSET
    data: Optional[list[WebhookSubscription]] = UNSET
    resumed_count: Optional[int] = UNSET
    """How many rules were put back into service."""

    gap: Optional[WebhookResumeGap] = UNSET
    """The window the resume closed, across the rules it cleared. Null when nothing was paused."""

    note: Optional[str] = UNSET
    """Present only when nothing changed, to say why."""


class ApiResponseWebhookSubscriptionResumeAllDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[WebhookSubscriptionDict]]
    resumed_count: NotRequired[int]
    gap: NotRequired[WebhookResumeGapDict]
    note: NotRequired[str]
