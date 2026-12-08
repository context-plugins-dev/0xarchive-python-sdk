from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incident import Incident, IncidentDict
from .meta import Meta, MetaDict
from .pagination import Pagination, PaginationDict


class DefaultShapeListIncidents(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    incidents: Optional[list[Incident]] = UNSET
    pagination: Optional[Pagination] = UNSET
    """Pagination info"""

    success: Literal[True] = True
    meta: Meta


class DefaultShapeListIncidentsDict(TypedDict):
    incidents: NotRequired[list[IncidentDict]]
    pagination: NotRequired[PaginationDict]
    success: Literal[True]
    meta: MetaDict
