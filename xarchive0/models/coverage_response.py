from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exchange_coverage_response import ExchangeCoverageResponse, ExchangeCoverageResponseDict


class CoverageResponse(SdkBaseModel):
    """Overall coverage response"""

    exchanges: Optional[list[ExchangeCoverageResponse]] = UNSET


class CoverageResponseDict(TypedDict):
    exchanges: NotRequired[list[ExchangeCoverageResponseDict]]
