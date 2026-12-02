from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3KeysRequest(SdkBaseModel):
    message: str
    """The SIWE message from the challenge endpoint"""

    signature: str
    """Hex-encoded signature from personal_sign (0x-prefixed)"""


class Web3KeysRequestDict(TypedDict):
    message: str
    signature: str
