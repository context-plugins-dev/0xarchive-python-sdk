from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_meta import ApiMeta, ApiMetaDict


class ApiResponseSpotTwapArray(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[list[dict[str, Any]]] = UNSET
    meta: Optional[ApiMeta] = UNSET
    """Response metadata"""


class ApiResponseSpotTwapArrayDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[list[dict[str, Any]]]
    meta: NotRequired[ApiMetaDict]
