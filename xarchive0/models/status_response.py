from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_type_status import DataTypeStatus, DataTypeStatusDict
from .enums.status_status_response import StatusStatusResponseOrStr
from .exchange_status import ExchangeStatus, ExchangeStatusDict


class StatusResponse(SdkBaseModel):
    """Overall system status"""

    status: Optional[StatusStatusResponseOrStr] = UNSET
    """Overall system status"""

    updated_at: Optional[RFC3339DateTime] = UNSET
    """When this status was computed"""

    exchanges: Optional[dict[str, ExchangeStatus]] = UNSET
    """Per-exchange status"""

    data_types: Optional[dict[str, DataTypeStatus]] = UNSET
    """Per-data-type status"""

    active_incidents: Optional[int] = UNSET
    """Number of active incidents"""


class StatusResponseDict(TypedDict):
    status: NotRequired[StatusStatusResponseOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    exchanges: NotRequired[dict[str, ExchangeStatusDict]]
    data_types: NotRequired[dict[str, DataTypeStatusDict]]
    active_incidents: NotRequired[int]
