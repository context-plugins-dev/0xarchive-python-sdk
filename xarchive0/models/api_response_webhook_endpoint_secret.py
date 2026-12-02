from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_endpoint_secret import WebhookEndpointSecret, WebhookEndpointSecretDict


class ApiResponseWebhookEndpointSecret(SdkBaseModel):
    """API response containing a rotated signing secret."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookEndpointSecret] = UNSET
    """A freshly rotated signing secret."""

    note: Optional[str] = UNSET
    """How long the previous secret keeps verifying."""


class ApiResponseWebhookEndpointSecretDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookEndpointSecretDict]
    note: NotRequired[str]
