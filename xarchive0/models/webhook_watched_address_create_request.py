from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class WebhookWatchedAddressCreateRequest(SdkBaseModel):
    """A wallet to add to your watched list."""

    address: str
    """A 0x prefixed 40 hex character wallet address. Stored lowercase."""

    label: str = ""
    """Your own label for the wallet. At most 64 characters."""


class WebhookWatchedAddressCreateRequestDict(TypedDict):
    address: str
    label: NotRequired[str]
