from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.side0_x_archive_lighter_l3_order_book_api import Side0XArchiveLighterL3OrderBookApiOrStr


class L3Order(SdkBaseModel):
    """Individual resting order in a Lighter L3 snapshot."""

    order_index: int
    """Numeric order index assigned by Lighter."""

    owner_account_index: int
    """Numeric Lighter account index associated with the resting order."""

    side: Side0XArchiveLighterL3OrderBookApiOrStr
    """Book side."""

    price: float
    """Lighter venue-native resting order price."""

    remaining_size: float
    """Remaining venue-native order size."""

    original_size: float
    """Original venue-native order size."""


class L3OrderDict(TypedDict):
    order_index: int
    owner_account_index: int
    side: Side0XArchiveLighterL3OrderBookApiOrStr
    price: float
    remaining_size: float
    original_size: float
