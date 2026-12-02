from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_estimate import WebhookEstimate, WebhookEstimateDict


class ApiResponseWebhookEstimate(SdkBaseModel):
    """API response containing a subscription estimate."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookEstimate] = UNSET
    """How often a would-be subscription would have fired over the requested window. Nothing is stored and no delivery
    is sent."""


class ApiResponseWebhookEstimateDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookEstimateDict]
