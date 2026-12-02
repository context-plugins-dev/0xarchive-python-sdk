from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Web3SubscribeResponse(SdkBaseModel):
    api_key: Optional[str] = UNSET
    """The generated API key for the new subscription"""

    tier: Optional[str] = UNSET
    """The subscription tier activated"""

    expires_at: Optional[RFC3339DateTime] = UNSET
    """Subscription expiration date (30 days from purchase)"""

    wallet_address: Optional[str] = UNSET
    """The wallet address associated with the subscription"""

    tx_hash: OptionalNullable[str] = UNSET
    """On-chain transaction hash for the USDC transfer (if settled)"""


class Web3SubscribeResponseDict(TypedDict):
    api_key: NotRequired[str]
    tier: NotRequired[str]
    expires_at: NotRequired[RFC3339DateTime]
    wallet_address: NotRequired[str]
    tx_hash: NotRequired[str | None]
