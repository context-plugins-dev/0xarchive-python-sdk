from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3RevokeRequest(SdkBaseModel):
    message: str
    """The SIWE message from the challenge endpoint"""

    signature: str
    """Hex-encoded signature from personal_sign (0x-prefixed)"""

    key_id: UUID
    """UUID of the key to revoke"""


class Web3RevokeRequestDict(TypedDict):
    message: str
    signature: str
    key_id: UUID
