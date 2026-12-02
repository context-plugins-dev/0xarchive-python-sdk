from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WebhookWatchedAddress(SdkBaseModel):
    """A wallet on your watched list. Address scoped event types report only on these."""

    id: UUID
    """Watched address identifier."""

    address: str
    """The wallet, stored lowercase."""

    label: str
    """Your own label for the wallet. At most 64 characters."""

    created_at: RFC3339DateTime
    """When the wallet was added."""


class WebhookWatchedAddressDict(TypedDict):
    id: UUID
    address: str
    label: str
    created_at: RFC3339DateTime
