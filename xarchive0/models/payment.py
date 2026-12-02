from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Payment(SdkBaseModel):
    amount: Optional[str] = UNSET
    """Amount in micro-USDC (6 decimals)"""

    pay_to: Optional[str] = UNSET
    """Treasury address to send USDC to"""

    network: Optional[str] = UNSET
    """Blockchain network"""


class PaymentDict(TypedDict):
    amount: NotRequired[str]
    pay_to: NotRequired[str]
    network: NotRequired[str]
