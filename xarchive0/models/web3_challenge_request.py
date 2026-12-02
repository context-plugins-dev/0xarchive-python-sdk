from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3ChallengeRequest(SdkBaseModel):
    address: str
    """Ethereum wallet address"""


class Web3ChallengeRequestDict(TypedDict):
    address: str
