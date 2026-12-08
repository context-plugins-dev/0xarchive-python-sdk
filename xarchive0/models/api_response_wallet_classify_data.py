from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .wallet_classify_data import WalletClassifyData, WalletClassifyDataDict


class ApiResponseWalletClassifyData(SdkBaseModel):
    """API response containing bulk wallet classification results."""

    success: Optional[bool] = UNSET
    data: Optional[WalletClassifyData] = UNSET
    """Bulk wallet classification response body."""

    meta: Optional[ResponseMeta] = UNSET
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseWalletClassifyDataDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WalletClassifyDataDict]
    meta: NotRequired[ResponseMetaDict]
