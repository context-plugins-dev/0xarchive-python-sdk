from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_dry_run import WebhookDryRun, WebhookDryRunDict


class ApiResponseWebhookDryRun(SdkBaseModel):
    """API response containing a subscription dry-run."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookDryRun] = UNSET
    """Which occurrences in the requested window a would-be subscription would have delivered. Nothing is stored and no
    delivery is sent."""


class ApiResponseWebhookDryRunDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookDryRunDict]
