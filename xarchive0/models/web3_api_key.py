from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Web3ApiKey(SdkBaseModel):
    id: Optional[UUID] = UNSET
    """Unique key ID"""

    name: Optional[str] = UNSET
    """Key name"""

    key_prefix: Optional[str] = UNSET
    """First characters of the key for identification"""

    is_active: Optional[bool] = UNSET
    """Whether the key is currently active"""

    last_used_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Last usage timestamp"""

    created_at: Optional[RFC3339DateTime] = UNSET
    """Creation timestamp"""


class Web3ApiKeyDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    key_prefix: NotRequired[str]
    is_active: NotRequired[bool]
    last_used_at: NotRequired[RFC3339DateTime | None]
    created_at: NotRequired[RFC3339DateTime]
