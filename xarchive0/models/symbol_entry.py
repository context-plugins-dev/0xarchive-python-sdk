from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class SymbolEntry(SdkBaseModel):
    """Public market symbol entry."""

    model_config = ConfigDict(extra="forbid")

    symbol: str
    exchange: str
    """Venue-family key. The ``exchange`` filter of ``/v1/symbols`` takes the same values."""

    coverage_from: OptionalNullable[RFC3339DateTime] = UNSET
    coverage_to: OptionalNullable[RFC3339DateTime] = UNSET
    data_types: list[str]
    coverage_by_type: Optional[dict[str, RFC3339DateTime]] = UNSET
    size_per_day: Optional[dict[str, float]] = UNSET
    slug: OptionalNullable[str] = UNSET
    """HIP-4 slug when available."""

    outcome_pair: OptionalNullable[list[str]] = UNSET
    display_title: OptionalNullable[str] = UNSET
    is_settled: OptionalNullable[bool] = UNSET
    is_active: OptionalNullable[bool] = UNSET


class SymbolEntryDict(TypedDict):
    symbol: str
    exchange: str
    coverage_from: NotRequired[RFC3339DateTime | None]
    coverage_to: NotRequired[RFC3339DateTime | None]
    data_types: list[str]
    coverage_by_type: NotRequired[dict[str, RFC3339DateTime]]
    size_per_day: NotRequired[dict[str, float]]
    slug: NotRequired[str | None]
    outcome_pair: NotRequired[list[str] | None]
    display_title: NotRequired[str | None]
    is_settled: NotRequired[bool | None]
    is_active: NotRequired[bool | None]
