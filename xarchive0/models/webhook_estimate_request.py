from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_subscription_config import WebhookSubscriptionConfig, WebhookSubscriptionConfigDict


class WebhookEstimateRequest(SdkBaseModel):
    """A would-be subscription to evaluate against history. Same shape as a create, without the endpoint, plus the
    window."""

    event_type: str
    """Event type to evaluate."""

    config: Optional[WebhookSubscriptionConfig] = UNSET
    """Rule configuration to evaluate. ``filters`` is accepted as an alias."""

    filters: Optional[WebhookSubscriptionConfig] = UNSET
    """Alias of ``config``. Send one or the other."""

    lookback_days: int = 7
    """Days of history to evaluate, ending now. Between 1 and 30; a value outside that range is refused with a 400. Some
    event types evaluate a shorter window (for example 7 days for ``account.fill``); the response's ``days`` and
    ``basis.note`` then say so."""


class WebhookEstimateRequestDict(TypedDict):
    event_type: str
    config: NotRequired[WebhookSubscriptionConfigDict]
    filters: NotRequired[WebhookSubscriptionConfigDict]
    lookback_days: NotRequired[int]
