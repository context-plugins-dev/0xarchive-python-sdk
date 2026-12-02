from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookLimitUsage(SdkBaseModel):
    """One cap: what the plan allows, what is in use, and what is left."""

    used: int
    """In use now."""

    limit: int
    """What the plan allows. Zero on a plan without webhook delivery."""

    remaining: int
    """What is left, never below zero. A plan change can leave an account legitimately over a cap."""


class WebhookLimitUsageDict(TypedDict):
    used: int
    limit: int
    remaining: int
