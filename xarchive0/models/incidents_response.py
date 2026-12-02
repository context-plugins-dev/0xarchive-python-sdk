from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incident import Incident, IncidentDict
from .pagination import Pagination, PaginationDict


class IncidentsResponse(SdkBaseModel):
    """Incidents list response"""

    incidents: Optional[list[Incident]] = UNSET
    pagination: Optional[Pagination] = UNSET
    """Pagination info"""


class IncidentsResponseDict(TypedDict):
    incidents: NotRequired[list[IncidentDict]]
    pagination: NotRequired[PaginationDict]
