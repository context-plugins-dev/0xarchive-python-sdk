from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class WebhookPausedSubscriptions(SdkBaseModel):
    """Paused rules on the account. Always present, so zero paused needs no special case."""

    count: int
    """How many rules are paused and delivering nothing."""

    earliest_paused_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Start of the oldest pause still in force."""

    reasons: list[str]
    """Distinct causes across the paused rules: the account reached its daily delivery limit, or the plan does not
    include webhook delivery."""

    message: Optional[str] = UNSET
    """What is paused and what clears it, in plain words. Present only when something is paused."""


class WebhookPausedSubscriptionsDict(TypedDict):
    count: int
    earliest_paused_at: NotRequired[RFC3339DateTime | None]
    reasons: list[str]
    message: NotRequired[str]
