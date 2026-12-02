from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatsResponse(SdkBaseModel):
    """Public lightweight API/site statistics."""

    l4_open_orders: Optional[int] = UNSET
    """Current L4 open-order count used by public status/product surfaces."""


class StatsResponseDict(TypedDict):
    l4_open_orders: NotRequired[int]
