from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SpotPair(SdkBaseModel):
    """Hyperliquid Spot pair metadata."""

    symbol: Optional[str] = UNSET
    base: Optional[str] = UNSET
    quote: Optional[str] = UNSET


class SpotPairDict(TypedDict):
    symbol: NotRequired[str]
    base: NotRequired[str]
    quote: NotRequired[str]
