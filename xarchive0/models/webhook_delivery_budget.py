from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WebhookDeliveryBudget(SdkBaseModel):
    """Today's delivery budget. The budget resets on its own; a paused rule does not."""

    used: int
    """Deliveries today."""

    limit: int | None
    """Deliveries a day the plan allows. Null when the plan has no ceiling."""

    remaining: int | None
    """Deliveries left today, never below zero. Null when the plan has no ceiling."""

    unlimited: bool
    """True when the plan has no daily ceiling."""

    resets_at: RFC3339DateTime
    """When the budget resets."""

    resets_at_note: Optional[str] = UNSET
    """Present only while something is paused, to say that the reset time is the budget's and not the pause's."""


class WebhookDeliveryBudgetDict(TypedDict):
    used: int
    limit: int | None
    remaining: int | None
    unlimited: bool
    resets_at: RFC3339DateTime
    resets_at_note: NotRequired[str]
