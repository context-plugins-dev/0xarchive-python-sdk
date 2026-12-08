from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exchange_coverage_response import ExchangeCoverageResponse, ExchangeCoverageResponseDict
from .meta import Meta, MetaDict


class DefaultShapeGetDataQualityCoverage(SdkBaseModel):
    """Without ``0xArchive-Version``: the route's own object plus ``success`` and ``meta.request_id``."""

    exchanges: Optional[list[ExchangeCoverageResponse]] = UNSET
    success: Literal[True] = True
    meta: Meta


class DefaultShapeGetDataQualityCoverageDict(TypedDict):
    exchanges: NotRequired[list[ExchangeCoverageResponseDict]]
    success: Literal[True]
    meta: MetaDict
