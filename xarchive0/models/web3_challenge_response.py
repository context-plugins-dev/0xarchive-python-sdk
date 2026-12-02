from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Web3ChallengeResponse(SdkBaseModel):
    message: Optional[str] = UNSET
    """SIWE message to sign with personal_sign (EIP-191)"""

    nonce: Optional[str] = UNSET
    """Single-use nonce (expires after 10 minutes)"""


class Web3ChallengeResponseDict(TypedDict):
    message: NotRequired[str]
    nonce: NotRequired[str]
