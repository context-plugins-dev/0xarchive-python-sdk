from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class PositionsFreshness(SdkBaseModel):
    """Freshness of one positions product."""

    venue: str
    """``hyperliquid``, ``lighter``, or ``rh_lighter``."""

    product: str
    """``core``, ``hip3``, ``lighter``, or ``rh_lighter``."""

    live_snapshot_ts: RFC3339DateTime | None
    """Latest live snapshot."""

    live_age_seconds: int | None
    """Age of the latest live snapshot in seconds."""

    stale: bool
    """True when the latest live snapshot is older than 12 minutes, or there is none."""

    live_quality: str | None
    """Quality of the latest live snapshot."""

    hourly_snapshot_ts: RFC3339DateTime | None
    """Latest committed hourly snapshot."""

    built_through: RFC3339DateTime | None
    """Every event before this instant is built into the change log and as-of state."""

    finalized_through: RFC3339DateTime | None
    """Every event before this instant is final and will not be re-derived."""


class PositionsFreshnessDict(TypedDict):
    venue: str
    product: str
    live_snapshot_ts: RFC3339DateTime | None
    live_age_seconds: int | None
    stale: bool
    live_quality: str | None
    hourly_snapshot_ts: RFC3339DateTime | None
    built_through: RFC3339DateTime | None
    finalized_through: RFC3339DateTime | None
