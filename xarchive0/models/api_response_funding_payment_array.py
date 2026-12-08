from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .funding_payment import FundingPayment, FundingPaymentDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponseFundingPaymentArray(SdkBaseModel):
    """Funding payments ordered by timestamp, then symbol."""

    success: bool
    data: list[FundingPayment]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseFundingPaymentArrayDict(TypedDict):
    success: bool
    data: list[FundingPaymentDict]
    meta: PositionsMetaDict
