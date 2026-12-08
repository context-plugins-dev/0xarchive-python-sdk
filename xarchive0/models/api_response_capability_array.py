from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .capability import Capability, CapabilityDict
from .response_meta0_xarchive_system_api import ResponseMeta0XarchiveSystemApi, ResponseMeta0XarchiveSystemApiDict


class ApiResponseCapabilityArray(SdkBaseModel):
    success: bool
    data: list[Capability]
    meta: ResponseMeta0XarchiveSystemApi
    """Response metadata. Every 2xx JSON response carries ``meta.request_id``; list payloads add ``count``; cursor-paged
    routes add ``has_more`` and, when another page follows, ``next_cursor``; per-symbol routes add ``symbol`` and
    ``venue``. Fields that do not apply to a route are omitted."""


class ApiResponseCapabilityArrayDict(TypedDict):
    success: bool
    data: list[CapabilityDict]
    meta: ResponseMeta0XarchiveSystemApiDict
