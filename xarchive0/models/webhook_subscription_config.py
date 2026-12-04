from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unions.venue0_x_archive_webhooks_previews_api import (
    Venue0XArchiveWebhooksPreviewsApi,
    Venue0XArchiveWebhooksPreviewsApiDict,
)
from .webhook_subscription_condition import WebhookSubscriptionCondition, WebhookSubscriptionConditionDict


class WebhookSubscriptionConfig(SdkBaseModel):
    """What a subscription matches on. Every key is checked against the event type's catalog declaration, so an unknown
    key, an undeclared parameter or a condition on an undeclared metric is refused rather than ignored. The stored
    config is the normalised form: venues and addresses lowercased, declared parameters filled in at their defaults, and
    operators written in their canonical spelling."""

    venue: Optional[Venue0XArchiveWebhooksPreviewsApi] = UNSET
    """Venue or venues to match, from the event type's ``venues`` list. Accepts a single string, a pipe separated string
    or a list. Omit to match every covered venue."""

    symbols: Optional[list[str]] = UNSET
    """Instrument symbols to match. Omit to match every symbol."""

    addresses: Optional[list[str]] = UNSET
    """Wallets to match, for an address scoped event type. Every address must already be on your watched list. Omit to
    match all of them."""

    params: Optional[dict[str, Any]] = UNSET
    """Parameter values for the event type, keyed by the parameter names it declares. A declared parameter you leave out
    is stored at its default. A declared parameter may also be written at the top level of the config."""

    conditions: Optional[list[WebhookSubscriptionCondition]] = UNSET
    """Conditions on the event's metrics, all of which must hold for a delivery. At most 16 per subscription."""

    min_notional_usd: Optional[float] = UNSET
    """Shorthand for a ``notional_usd`` at-or-above condition, kept for compatibility. It is stored as a condition, and
    it is mirrored back here as the loosest notional lower bound the config carries."""


class WebhookSubscriptionConfigDict(TypedDict):
    venue: NotRequired[Venue0XArchiveWebhooksPreviewsApiDict]
    symbols: NotRequired[list[str]]
    addresses: NotRequired[list[str]]
    params: NotRequired[dict[str, Any]]
    conditions: NotRequired[list[WebhookSubscriptionConditionDict]]
    min_notional_usd: NotRequired[float]
