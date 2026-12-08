from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict
from .twap_record import TwapRecord, TwapRecordDict


class ApiResponseTwapArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[TwapRecord]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Deprecated name of ``ResponseMeta``, kept so existing references resolve."""


class ApiResponseTwapArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[TwapRecordDict]]
    meta: NotRequired[ApiMetaDict]
