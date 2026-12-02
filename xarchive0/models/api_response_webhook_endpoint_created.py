from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_endpoint_created import WebhookEndpointCreated, WebhookEndpointCreatedDict


class ApiResponseWebhookEndpointCreated(SdkBaseModel):
    """API response containing a newly created endpoint and its signing secret."""

    success: Optional[bool] = UNSET
    data: Optional[WebhookEndpointCreated] = UNSET
    """A newly created endpoint, including the signing secret. This is one of the two responses that carry the secret;
    the other is a rotation. Store it now, because it is not shown again."""

    note: Optional[str] = UNSET
    """That the secret is shown once."""


class ApiResponseWebhookEndpointCreatedDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WebhookEndpointCreatedDict]
    note: NotRequired[str]
