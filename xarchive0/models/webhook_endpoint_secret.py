from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookEndpointSecret(SdkBaseModel):
    """A freshly rotated signing secret."""

    secret: str
    """The new signing secret. The previous one keeps verifying for 24 hours so a receiver can roll over without
    dropping deliveries."""


class WebhookEndpointSecretDict(TypedDict):
    secret: str
