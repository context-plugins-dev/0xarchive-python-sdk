from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.tier import TierOrStr


class Web3SubscribeRequest(SdkBaseModel):
    tier: TierOrStr
    """Subscription tier to purchase"""


class Web3SubscribeRequestDict(TypedDict):
    tier: TierOrStr
