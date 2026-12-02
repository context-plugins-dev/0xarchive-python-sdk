from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3VerifyRequest(SdkBaseModel):
    message: str
    """SIWE message returned by ``/v1/auth/web3/challenge`` and signed by the wallet."""

    signature: str
    """65-byte hex ECDSA signature, with or without 0x prefix."""


class Web3VerifyRequestDict(TypedDict):
    message: str
    signature: str
