from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HealthResponse(SdkBaseModel):
    status: Optional[str] = UNSET


class HealthResponseDict(TypedDict):
    status: NotRequired[str]
