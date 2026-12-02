from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status0_x_archive_webhooks_subscriptions_api import Status0XArchiveWebhooksSubscriptionsApiOrStr
from .webhook_subscription_config import WebhookSubscriptionConfig, WebhookSubscriptionConfigDict


class WebhookSubscription(SdkBaseModel):
    """A rule: one event type, one configuration, delivered to one endpoint."""

    id: UUID
    """Subscription identifier."""

    endpoint_id: UUID
    """Endpoint that receives this rule's deliveries."""

    event_type: str
    """Event type this rule subscribes to."""

    filters: WebhookSubscriptionConfig
    """What a subscription matches on. Every key is checked against the event type's catalog declaration, so an unknown
    key, an undeclared parameter or a condition on an undeclared metric is refused rather than ignored. The stored
    config is the normalised form: venues and addresses lowercased, declared parameters filled in at their defaults, and
    operators written in their canonical spelling."""

    enabled: bool
    """Your own on and off switch. Resuming a paused rule never changes it."""

    created_at: RFC3339DateTime
    """When the rule was created."""

    status: Status0XArchiveWebhooksSubscriptionsApiOrStr
    """``active`` is serving. ``auto_paused`` means delivery was paused for you and nothing is being sent; it stays
    paused until you resume it."""

    pause_message: Optional[str] = UNSET
    """Why this rule is paused and what clears it, in plain words. Present only while the rule is paused."""

    paused_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Start of the current gap. Null while the rule is serving."""

    pause_reason: OptionalNullable[str] = UNSET
    """Machine readable cause of the current pause, either ``deliveries_per_day_cap`` (the account reached its daily
    delivery limit) or ``plan_no_webhooks`` (the plan does not include webhook delivery). Null while the rule is
    serving. Render ``pause_message`` for people."""

    suppressed_count: int
    """Matches observed but not delivered since the current pause began. A lower bound, not a total: occurrences no
    active rule asked for are never looked at."""

    suppressed_first_at: OptionalNullable[RFC3339DateTime] = UNSET
    """First suppressed match of the current pause."""

    suppressed_last_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Most recent suppressed match of the current pause."""

    last_paused_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Start of the last pause that has already ended."""

    last_resumed_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When that pause ended."""

    last_pause_reason: OptionalNullable[str] = UNSET
    """Cause of the last pause that has already ended, in the same vocabulary as ``pause_reason``."""

    last_suppressed_count: int
    """Matches suppressed during the last pause that has already ended."""

    last_suppressed_first_at: OptionalNullable[RFC3339DateTime] = UNSET
    """First suppressed match of that pause."""

    last_suppressed_last_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Most recent suppressed match of that pause."""


class WebhookSubscriptionDict(TypedDict):
    id: UUID
    endpoint_id: UUID
    event_type: str
    filters: WebhookSubscriptionConfigDict
    enabled: bool
    created_at: RFC3339DateTime
    status: Status0XArchiveWebhooksSubscriptionsApiOrStr
    pause_message: NotRequired[str]
    paused_at: NotRequired[RFC3339DateTime | None]
    pause_reason: NotRequired[str | None]
    suppressed_count: int
    suppressed_first_at: NotRequired[RFC3339DateTime | None]
    suppressed_last_at: NotRequired[RFC3339DateTime | None]
    last_paused_at: NotRequired[RFC3339DateTime | None]
    last_resumed_at: NotRequired[RFC3339DateTime | None]
    last_pause_reason: NotRequired[str | None]
    last_suppressed_count: int
    last_suppressed_first_at: NotRequired[RFC3339DateTime | None]
    last_suppressed_last_at: NotRequired[RFC3339DateTime | None]
