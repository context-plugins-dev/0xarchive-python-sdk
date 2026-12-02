from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiLatency(SdkBaseModel):
    current_ms: Optional[int] = UNSET
    avg_1h_ms: Optional[int] = UNSET
    avg_24h_ms: Optional[int] = UNSET


class ApiLatencyDict(TypedDict):
    current_ms: NotRequired[int]
    avg_1h_ms: NotRequired[int]
    avg_24h_ms: NotRequired[int]
