from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_tklmja import StatusVariantTklmjaOrStr


class ExchangeStatus(SdkBaseModel):
    """Status of a single exchange"""

    status: Optional[StatusVariantTklmjaOrStr] = UNSET
    last_data_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp of last received data"""

    latency_ms: OptionalNullable[int] = UNSET
    """Current latency in milliseconds"""


class ExchangeStatusDict(TypedDict):
    status: NotRequired[StatusVariantTklmjaOrStr]
    last_data_at: NotRequired[RFC3339DateTime | None]
    latency_ms: NotRequired[int | None]
