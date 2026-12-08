from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Meta(SdkBaseModel):
    request_id: UUID
    """Unique request ID for support."""


class MetaDict(TypedDict):
    request_id: UUID
