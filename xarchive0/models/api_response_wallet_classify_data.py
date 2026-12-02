from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .wallet_classify_data import WalletClassifyData, WalletClassifyDataDict


class ApiResponseWalletClassifyData(SdkBaseModel):
    """API response containing bulk wallet classification results."""

    success: Optional[bool] = UNSET
    data: Optional[WalletClassifyData] = UNSET
    """Bulk wallet classification response body."""

    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseWalletClassifyDataDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WalletClassifyDataDict]
    meta: NotRequired[ApiMetaDict]
