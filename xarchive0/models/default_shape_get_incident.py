from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.severity import SeverityOrStr
from .enums.status_open import StatusOpenOrStr
from .meta import Meta, MetaDict


class DefaultShapeGetIncident(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    id: Optional[str] = UNSET
    """Unique incident ID"""

    status: Optional[StatusOpenOrStr] = UNSET
    severity: Optional[SeverityOrStr] = UNSET
    exchange: OptionalNullable[str] = UNSET
    """Affected exchange"""

    data_types: Optional[list[str]] = UNSET
    """Affected data types"""

    symbols_affected: Optional[list[str]] = UNSET
    """Affected symbols"""

    started_at: Optional[RFC3339DateTime] = UNSET
    resolved_at: OptionalNullable[RFC3339DateTime] = UNSET
    duration_minutes: OptionalNullable[int] = UNSET
    title: Optional[str] = UNSET
    description: OptionalNullable[str] = UNSET
    root_cause: OptionalNullable[str] = UNSET
    resolution: OptionalNullable[str] = UNSET
    records_affected: OptionalNullable[int] = UNSET
    records_recovered: OptionalNullable[int] = UNSET
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetIncidentDict(TypedDict):
    id: NotRequired[str]
    status: NotRequired[StatusOpenOrStr]
    severity: NotRequired[SeverityOrStr]
    exchange: NotRequired[str | None]
    data_types: NotRequired[list[str]]
    symbols_affected: NotRequired[list[str]]
    started_at: NotRequired[RFC3339DateTime]
    resolved_at: NotRequired[RFC3339DateTime | None]
    duration_minutes: NotRequired[int | None]
    title: NotRequired[str]
    description: NotRequired[str | None]
    root_cause: NotRequired[str | None]
    resolution: NotRequired[str | None]
    records_affected: NotRequired[int | None]
    records_recovered: NotRequired[int | None]
    success: Literal[True]
    meta: MetaDict
