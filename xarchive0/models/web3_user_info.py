from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3UserInfo(SdkBaseModel):
    id: UUID
    email: str
    """Account email associated with the wallet user."""

    tier: str
    """Current subscription tier."""

    wallet_address: str
    """Authenticated wallet address."""


class Web3UserInfoDict(TypedDict):
    id: UUID
    email: str
    tier: str
    wallet_address: str
