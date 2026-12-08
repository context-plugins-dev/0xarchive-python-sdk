from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .incident import Incident, IncidentDict
from .response_meta0_xarchive_system_api import ResponseMeta0XarchiveSystemApi, ResponseMeta0XarchiveSystemApiDict


class V1StatusIncidentsResponseGetPublicIncident(SdkBaseModel):
    success: Literal[True] = True
    data: Incident
    """Data quality incident"""

    meta: ResponseMeta0XarchiveSystemApi
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class V1StatusIncidentsResponseGetPublicIncidentDict(TypedDict):
    success: Literal[True]
    data: IncidentDict
    meta: ResponseMeta0XarchiveSystemApiDict
