from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_type_status import DataTypeStatus, DataTypeStatusDict
from .enums.status import StatusOrStr
from .exchange_status import ExchangeStatus, ExchangeStatusDict
from .meta import Meta, MetaDict


class DefaultShape(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    status: Optional[StatusOrStr] = UNSET
    """Overall system status"""

    updated_at: Optional[RFC3339DateTime] = UNSET
    """When this status was computed"""

    exchanges: Optional[dict[str, ExchangeStatus]] = UNSET
    """Per-exchange status"""

    data_types: Optional[dict[str, DataTypeStatus]] = UNSET
    """Per-data-type status"""

    active_incidents: Optional[int] = UNSET
    """Number of active incidents"""

    success: Literal[True] = True
    meta: Meta


class DefaultShapeDict(TypedDict):
    status: NotRequired[StatusOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    exchanges: NotRequired[dict[str, ExchangeStatusDict]]
    data_types: NotRequired[dict[str, DataTypeStatusDict]]
    active_incidents: NotRequired[int]
    success: Literal[True]
    meta: MetaDict
