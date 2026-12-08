from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .wallet_profile import WalletProfile, WalletProfileDict


class ApiResponseWalletProfile(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[WalletProfile] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Deprecated name of ``ResponseMeta``, kept so existing references resolve."""


class ApiResponseWalletProfileDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[WalletProfileDict]
    meta: NotRequired[ApiMetaDict]
