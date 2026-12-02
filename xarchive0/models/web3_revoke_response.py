from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Web3RevokeResponse(SdkBaseModel):
    message: Optional[str] = UNSET
    """Confirmation message"""

    wallet_address: Optional[str] = UNSET
    """The wallet address that owned the key"""


class Web3RevokeResponseDict(TypedDict):
    message: NotRequired[str]
    wallet_address: NotRequired[str]
