from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_subscription_config import WebhookSubscriptionConfig, WebhookSubscriptionConfigDict


class WebhookSubscriptionUpdateRequest(SdkBaseModel):
    """Edit a rule in place. Send ``filters`` (or its alias ``config``), ``enabled``, or both; a field you leave out is
    left alone, and other keys are ignored. A configuration is validated exactly as on create. Send ``{}`` as the
    configuration to clear it. Changing the configuration never requires deleting and recreating the rule."""

    filters: Optional[WebhookSubscriptionConfig] = UNSET
    """New rule configuration."""

    config: Optional[WebhookSubscriptionConfig] = UNSET
    """Alias of ``filters``. Send one or the other."""

    enabled: Optional[bool] = UNSET
    """Your own on and off switch for the rule."""


class WebhookSubscriptionUpdateRequestDict(TypedDict):
    filters: NotRequired[WebhookSubscriptionConfigDict]
    config: NotRequired[WebhookSubscriptionConfigDict]
    enabled: NotRequired[bool]
