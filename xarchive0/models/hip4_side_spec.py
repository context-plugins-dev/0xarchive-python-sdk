from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.side0_x_archive_hip4_outcomes_instruments_api import Side0XArchiveHip4OutcomesInstrumentsApiOrInt


class Hip4SideSpec(SdkBaseModel):
    """Per-side spec nested in ``Hip4OutcomeAggregate.side_specs``. One element per side (typically two: side 0 = Yes,
    side 1 = No)."""

    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    """Side index: 0 = Yes, 1 = No"""

    name: str
    """Human label for this side"""

    coin: str
    """Coin identifier for this side. Returned in ``#``-prefixed form. REST paths accept either the bare numeric id
    (e.g. ``0``) or the ``#``-prefixed form (e.g. ``#0``)."""

    asset_id: int
    """Public asset ID for this side"""


class Hip4SideSpecDict(TypedDict):
    side: Side0XArchiveHip4OutcomesInstrumentsApiOrInt
    name: str
    coin: str
    asset_id: int
