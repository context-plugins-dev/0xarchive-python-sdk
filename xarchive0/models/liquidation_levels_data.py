from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source0_xarchive_hip3_liquidations_api import Source0XarchiveHip3LiquidationsApiOrStr
from .liquidation_level_bucket import LiquidationLevelBucket, LiquidationLevelBucketDict


class LiquidationLevelsData(SdkBaseModel):
    """Projected forced-liquidation levels computed from clearinghouse positions and margin state (positions plus
    maintenance-margin tiers), aggregated into price buckets around the snapshot mark price. Snapshots are computed
    roughly every 5 minutes; snapshot_ts identifies the snapshot served."""

    mid_price: float
    """Mark price at the snapshot, center of the requested range."""

    snapshot_ts: str
    """UTC snapshot time the levels reflect. Treat snapshots older than 2 hours as stale. By default a UTC string in
    ``YYYY-MM-DD HH:MM:SS.mmm`` form. With ``0xArchive-Version: 2026-10-01`` an RFC 3339 UTC string with millisecond
    precision, and ``snapshot_ts_ms`` carries the instant as Unix milliseconds."""

    snapshot_ts_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``snapshot_ts`` as Unix milliseconds."""

    block_number: int
    """Hyperliquid block height the snapshot reflects."""

    total_long: float
    """Total long notional at risk across the whole book, not only the returned window."""

    total_short: float
    """Total short notional at risk across the whole book."""

    flagged_notional: float
    """Notional reported in totals but computed approximately or not assigned to a returned bucket. For HIP-3,
    cross-margined exposure is reported here and excluded from buckets."""

    source: Source0XarchiveHip3LiquidationsApiOrStr
    """Snapshot storage form used to answer the request. raw means query-time bins over stored fine-grained levels;
    histogram means proportional re-binning of a retained base histogram."""

    source_bin_width: Optional[float] = UNSET
    """Stored source-bin width in price units. Present only when source is histogram."""

    levels: list[LiquidationLevelBucket]


class LiquidationLevelsDataDict(TypedDict):
    mid_price: float
    snapshot_ts: str
    snapshot_ts_ms: NotRequired[int]
    block_number: int
    total_long: float
    total_short: float
    flagged_notional: float
    source: Source0XarchiveHip3LiquidationsApiOrStr
    source_bin_width: NotRequired[float]
    levels: list[LiquidationLevelBucketDict]
