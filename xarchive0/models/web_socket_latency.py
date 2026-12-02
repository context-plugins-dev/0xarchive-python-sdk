from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class WebSocketLatency(SdkBaseModel):
    current_ms: Optional[int] = UNSET
    avg_1h_ms: Optional[int] = UNSET
    avg_24h_ms: Optional[int] = UNSET
    p99_24h_ms: OptionalNullable[int] = UNSET


class WebSocketLatencyDict(TypedDict):
    current_ms: NotRequired[int]
    avg_1h_ms: NotRequired[int]
    avg_24h_ms: NotRequired[int]
    p99_24h_ms: NotRequired[int | None]
