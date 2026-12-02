from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .hip4_open_interest_record import Hip4OpenInterestRecord, Hip4OpenInterestRecordDict


class ApiResponseHip4OpenInterest(SdkBaseModel):
    """API response wrapping a single HIP-4 per-side open-interest record"""

    success: Optional[bool] = UNSET
    data: Optional[Hip4OpenInterestRecord] = UNSET
    """HIP-4 per-side open-interest record. Mirrors the HIP-3 OI shape and adds ``outcome_id`` and ``side``.
    ``oracle_price`` is omitted for HIP-4 (outcomes have no oracle feed). Note: ``mark_price`` is an implied probability
    in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseHip4OpenInterestDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[Hip4OpenInterestRecordDict]
    meta: NotRequired[ApiMetaDict]
