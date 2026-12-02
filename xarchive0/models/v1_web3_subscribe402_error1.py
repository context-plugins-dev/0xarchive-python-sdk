from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment import Payment, PaymentDict


class V1Web3Subscribe402Error1(SdkBaseModel):
    payment: Optional[Payment] = UNSET


class V1Web3Subscribe402Error1Dict(TypedDict):
    payment: NotRequired[PaymentDict]
