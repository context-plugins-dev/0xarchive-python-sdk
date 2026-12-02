from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.side0_x_archive_hip4_outcomes_instruments_api import Side0XArchiveHip4OutcomesInstrumentsApiOrInt


class Hip4Outcome(SdkBaseModel):
    """HIP-4 per-side instrument metadata. One row per ``#N`` coin. Each outcome has two sides: side 0 (Yes) and side 1
    (No). Public asset_id formula: ``100_000_000 + 10*outcome_id + side``. Coin format: ``#<10*outcome_id + side>``."""

    outcome_id: int
    """Numeric outcome identifier"""

    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    """Side index: 0 = Yes, 1 = No"""

    asset_id: int
    """Public asset ID. Formula: ``100_000_000 + 10*outcome_id + side``."""

    coin: str
    """Coin identifier. Returned in ``#``-prefixed form. REST paths accept either the bare numeric id (e.g. ``0``) or
    the ``#``-prefixed form (e.g. ``#0``). Format: ``10*outcome_id + side``."""

    symbol: str
    """Same value as ``coin``. Provided for consistency with other venues."""

    name: OptionalNullable[str] = UNSET
    """Human-readable per-side market name"""

    description: OptionalNullable[str] = UNSET
    """Pipe-delimited recurring-market metadata"""

    side_name: OptionalNullable[str] = UNSET
    """Human label for this side (typically ``Yes`` or ``No``)"""

    recurring_class: OptionalNullable[str] = UNSET
    """Recurring market class (e.g., ``priceBinary``)"""

    recurring_underlying: OptionalNullable[str] = UNSET
    """Underlying asset for recurring price-binary outcomes"""

    recurring_expiry: OptionalNullable[RFC3339DateTime] = UNSET
    """Settlement timestamp (UTC)"""

    recurring_target_px: OptionalNullable[float] = UNSET
    """Target price for the binary outcome"""

    recurring_period: OptionalNullable[str] = UNSET
    """Cadence of the recurring market (e.g., ``1d``, ``1h``)"""

    builder_address: OptionalNullable[str] = UNSET
    """Builder wallet address that deployed the outcome"""

    is_settled: Optional[bool] = UNSET
    """Whether the outcome has settled. Once settled, live tracking ends for the market, but historical data remains
    queryable."""

    settlement_value: OptionalNullable[float] = UNSET
    """Settlement value once the outcome settles (0.0 or 1.0 for binary outcomes). Omitted while unsettled."""

    settlement_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Settlement timestamp (UTC). Omitted while unsettled."""

    first_seen_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When this outcome side was first observed by 0xArchive (UTC)"""

    last_updated_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp when the side metadata was last updated"""

    display_title: OptionalNullable[str] = UNSET
    """Per-side human-readable title, deterministic from parsed metadata."""

    slug: OptionalNullable[str] = UNSET
    """Per-side URL slug mirroring Hyperliquid's pattern."""


class Hip4OutcomeDict(TypedDict):
    outcome_id: int
    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    asset_id: int
    coin: str
    symbol: str
    name: NotRequired[str | None]
    description: NotRequired[str | None]
    side_name: NotRequired[str | None]
    recurring_class: NotRequired[str | None]
    recurring_underlying: NotRequired[str | None]
    recurring_expiry: NotRequired[RFC3339DateTime | None]
    recurring_target_px: NotRequired[float | None]
    recurring_period: NotRequired[str | None]
    builder_address: NotRequired[str | None]
    is_settled: NotRequired[bool]
    settlement_value: NotRequired[float | None]
    settlement_at: NotRequired[RFC3339DateTime | None]
    first_seen_at: NotRequired[RFC3339DateTime | None]
    last_updated_at: NotRequired[RFC3339DateTime | None]
    display_title: NotRequired[str | None]
    slug: NotRequired[str | None]
