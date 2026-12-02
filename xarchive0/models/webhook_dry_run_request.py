from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_subscription_config import WebhookSubscriptionConfig, WebhookSubscriptionConfigDict


class WebhookDryRunRequest(SdkBaseModel):
    """A would-be subscription to evaluate against recent history. Same shape as a create, without the endpoint, plus
    the window."""

    event_type: str
    """Event type to evaluate."""

    config: Optional[WebhookSubscriptionConfig] = UNSET
    """Rule configuration to evaluate. ``filters`` is accepted as an alias."""

    filters: Optional[WebhookSubscriptionConfig] = UNSET
    """Alias of ``config``. Send one or the other."""

    lookback_s: int = 3600
    """Seconds of history to scan, ending now. Between 60 and 86400 (24 hours); a value outside that range is refused
    with a 400."""

    limit: int = 100
    """Occurrences to return, newest first. Between 1 and 200; a value outside that range is refused with a 400."""


class WebhookDryRunRequestDict(TypedDict):
    event_type: str
    config: NotRequired[WebhookSubscriptionConfigDict]
    filters: NotRequired[WebhookSubscriptionConfigDict]
    lookback_s: NotRequired[int]
    limit: NotRequired[int]
