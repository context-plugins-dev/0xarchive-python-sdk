from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Suggestion(SdkBaseModel):
    """Present when the symbol exists on another venue: where to request it instead."""

    venue: Optional[str] = UNSET
    symbol: Optional[str] = UNSET
    endpoint: Optional[str] = UNSET


class SuggestionDict(TypedDict):
    venue: NotRequired[str]
    symbol: NotRequired[str]
    endpoint: NotRequired[str]
