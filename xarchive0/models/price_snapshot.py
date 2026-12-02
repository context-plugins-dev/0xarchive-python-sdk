from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class PriceSnapshot(SdkBaseModel):
    """Price snapshot with family-applicable price fields. Optional mark, oracle, or mid fields may be omitted when that
    route family does not supply them."""

    timestamp: RFC3339DateTime
    """Snapshot timestamp (UTC)"""

    mark_price: OptionalNullable[str] = UNSET
    """Mark price"""

    oracle_price: OptionalNullable[str] = UNSET
    """Oracle price"""

    mid_price: OptionalNullable[str] = UNSET
    """Mid price"""


class PriceSnapshotDict(TypedDict):
    timestamp: RFC3339DateTime
    mark_price: NotRequired[str | None]
    oracle_price: NotRequired[str | None]
    mid_price: NotRequired[str | None]
