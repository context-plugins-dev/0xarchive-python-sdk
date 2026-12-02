from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_summary import AccountSummary, AccountSummaryDict
from .positions_meta import PositionsMeta, PositionsMetaDict


class ApiResponseAccountSummaryArray(SdkBaseModel):
    """Account summaries (current: one per account or HIP-3 dex; history: one per hour)."""

    success: bool
    data: list[AccountSummary]
    meta: PositionsMeta
    """Response metadata of the account positions routes. Every instant is RFC 3339 UTC with milliseconds and comes from
    the data, never the request time."""


class ApiResponseAccountSummaryArrayDict(TypedDict):
    success: bool
    data: list[AccountSummaryDict]
    meta: PositionsMetaDict
