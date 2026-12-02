from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_resume_gap import WebhookResumeGap, WebhookResumeGapDict
from .webhook_subscription import WebhookSubscription, WebhookSubscriptionDict


class ApiResponseWebhookSubscriptionResume(SdkBaseModel):
    """API response for resuming one paused subscription."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookSubscription] = UNSET
    """A rule: one event type, one configuration, delivered to one endpoint."""

    gap: Optional[WebhookResumeGap] = UNSET
    """The window the resume closed. Null when the rule was already serving, in which case nothing was changed."""

    note: Optional[str] = UNSET
    """Present only when nothing changed, to say why."""


class ApiResponseWebhookSubscriptionResumeDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookSubscriptionDict]
    gap: NotRequired[WebhookResumeGapDict]
    note: NotRequired[str]
