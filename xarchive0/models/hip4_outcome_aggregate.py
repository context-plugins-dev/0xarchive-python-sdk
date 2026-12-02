from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .hip4_aggregated_oi import Hip4AggregatedOi, Hip4AggregatedOiDict
from .hip4_side_spec import Hip4SideSpec, Hip4SideSpecDict


class Hip4OutcomeAggregate(SdkBaseModel):
    """Per-outcome aggregate (both sides combined). Returned by ``/outcomes`` (list, without ``aggregated_oi``) and
    ``/outcomes/{outcome_id}`` (detail, with ``aggregated_oi`` populated)."""

    outcome_id: int
    """Numeric outcome identifier"""

    name: OptionalNullable[str] = UNSET
    """Human-readable outcome name (without per-side suffix)"""

    description_raw: OptionalNullable[str] = UNSET
    """Pipe-delimited recurring-market metadata as emitted upstream"""

    class_: OptionalNullable[str] = Field(default=UNSET, alias="class")
    """Outcome class (e.g., ``priceBinary``)"""

    underlying: OptionalNullable[str] = UNSET
    """Underlying asset for recurring price-binary outcomes"""

    expiry: OptionalNullable[RFC3339DateTime] = UNSET
    """Settlement timestamp (UTC)"""

    target_price: OptionalNullable[float] = UNSET
    """Target price for the binary outcome"""

    period: OptionalNullable[str] = UNSET
    """Cadence of the recurring market (e.g., ``1d``, ``1h``)"""

    side_specs: list[Hip4SideSpec]
    """Per-side specs. Typically two elements: side 0 (Yes) and side 1 (No)."""

    is_settled: bool
    """Whether the outcome has settled"""

    status: OptionalNullable[str] = UNSET
    """Lifecycle status (``live``, ``settled``, ...)"""

    source_seen_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Last time the outcome was seen upstream"""

    aggregated_oi: Optional[Hip4AggregatedOi] = UNSET
    """Display/paired/parity OI aggregates. Populated ONLY on the ``/outcomes/{outcome_id}`` detail response. Omitted
    (or null) on the ``/outcomes`` list response."""


class Hip4OutcomeAggregateDict(TypedDict):
    outcome_id: int
    name: NotRequired[str | None]
    description_raw: NotRequired[str | None]
    class_: NotRequired[str | None]
    underlying: NotRequired[str | None]
    expiry: NotRequired[RFC3339DateTime | None]
    target_price: NotRequired[float | None]
    period: NotRequired[str | None]
    side_specs: list[Hip4SideSpecDict]
    is_settled: bool
    status: NotRequired[str | None]
    source_seen_at: NotRequired[RFC3339DateTime | None]
    aggregated_oi: NotRequired[Hip4AggregatedOiDict]
