from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Pagination(SdkBaseModel):
    """Pagination info"""

    total: Optional[int] = UNSET
    """Total number of items"""

    limit: Optional[int] = UNSET
    """Page size limit"""

    offset: Optional[int] = UNSET
    """Current offset"""


class PaginationDict(TypedDict):
    total: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
