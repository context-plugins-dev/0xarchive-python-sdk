from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PriceLevel(SdkBaseModel):
    """Single price level in the order book"""

    px: str
    """Price"""

    sz: str
    """Total size at this price level"""

    n: int
    """Number of orders at this level"""


class PriceLevelDict(TypedDict):
    px: str
    sz: str
    n: int
