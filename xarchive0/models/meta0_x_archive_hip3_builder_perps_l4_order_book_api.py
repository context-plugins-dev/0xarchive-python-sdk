from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Meta0XArchiveHip3BuilderPerpsL4OrderBookApi(SdkBaseModel):
    count: Optional[int] = UNSET
    next_cursor: Optional[str] = UNSET
    request_id: Optional[UUID] = UNSET


class Meta0XArchiveHip3BuilderPerpsL4OrderBookApiDict(TypedDict):
    count: NotRequired[int]
    next_cursor: NotRequired[str]
    request_id: NotRequired[UUID]
