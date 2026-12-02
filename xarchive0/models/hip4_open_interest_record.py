from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.side0_x_archive_hip4_outcomes_instruments_api import Side0XArchiveHip4OutcomesInstrumentsApiOrInt


class Hip4OpenInterestRecord(SdkBaseModel):
    """HIP-4 per-side open-interest record. Mirrors the HIP-3 OI shape and adds ``outcome_id`` and ``side``.
    ``oracle_price`` is omitted for HIP-4 (outcomes have no oracle feed). Note: ``mark_price`` is an implied probability
    in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both."""

    coin: str
    """``#``-prefixed per-side coin identifier"""

    symbol: str
    """Same value as ``coin``. Provided for consistency with other venues."""

    outcome_id: int
    """Numeric outcome identifier"""

    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    """Side index: 0 = Yes, 1 = No"""

    timestamp: RFC3339DateTime
    """Snapshot timestamp (UTC)"""

    open_interest: str
    """Open interest in contracts (notional currency: USDH)"""

    mark_price: OptionalNullable[str] = UNSET
    """Implied probability in [0,1], NOT a USD price. Same field name as perps because Hyperliquid upstream uses
    ``markPx`` for both."""

    mid_price: OptionalNullable[str] = UNSET
    """Mid price (probability in [0,1])"""


class Hip4OpenInterestRecordDict(TypedDict):
    coin: str
    symbol: str
    outcome_id: int
    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    timestamp: RFC3339DateTime
    open_interest: str
    mark_price: NotRequired[str | None]
    mid_price: NotRequired[str | None]
