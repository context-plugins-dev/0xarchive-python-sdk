from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .webhook_delivery_budget import WebhookDeliveryBudget, WebhookDeliveryBudgetDict
from .webhook_limit_usage import WebhookLimitUsage, WebhookLimitUsageDict
from .webhook_paused_subscriptions import WebhookPausedSubscriptions, WebhookPausedSubscriptionsDict


class WebhookLimits(SdkBaseModel):
    """What this plan allows and what is in use, in one call. Every number is read from the same place the caps are
    enforced from, so a refusal and this report cannot disagree."""

    plan: str
    """The plan webhook decisions are priced at."""

    plan_label: OptionalNullable[str] = UNSET
    """The plan's display name, or null for a plan this build cannot name."""

    included: bool
    """Whether the plan has webhook delivery at all. False on Free, where every cap is zero."""

    preview_included: bool
    """Whether the estimate and the dry-run are available. True on every plan, including Free."""

    endpoints: WebhookLimitUsage
    """One cap: what the plan allows, what is in use, and what is left."""

    subscriptions: WebhookLimitUsage
    """One cap: what the plan allows, what is in use, and what is left."""

    watched_addresses: WebhookLimitUsage
    """One cap: what the plan allows, what is in use, and what is left."""

    deliveries_per_day: WebhookDeliveryBudget
    """Today's delivery budget. The budget resets on its own; a paused rule does not."""

    paused_subscriptions: WebhookPausedSubscriptions
    """Paused rules on the account. Always present, so zero paused needs no special case."""

    notice: Optional[str] = UNSET
    """Why the caps are zero, and what to do about it. Present only on a plan without webhook delivery."""


class WebhookLimitsDict(TypedDict):
    plan: str
    plan_label: NotRequired[str | None]
    included: bool
    preview_included: bool
    endpoints: WebhookLimitUsageDict
    subscriptions: WebhookLimitUsageDict
    watched_addresses: WebhookLimitUsageDict
    deliveries_per_day: WebhookDeliveryBudgetDict
    paused_subscriptions: WebhookPausedSubscriptionsDict
    notice: NotRequired[str]
