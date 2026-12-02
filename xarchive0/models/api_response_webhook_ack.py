from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiResponseWebhookAck(SdkBaseModel):
    """API response for a webhook management call that returns nothing beyond confirmation."""

    success: bool


class ApiResponseWebhookAckDict(TypedDict):
    success: bool
