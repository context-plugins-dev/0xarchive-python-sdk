from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorError(SdkBaseModel):
    """Error response"""

    code: Optional[int] = UNSET
    """HTTP status code"""

    error: Optional[str] = UNSET
    """Error message"""

    error_code: Optional[str] = UNSET
    """Machine-readable error code. Common values: ``invalid_query_params`` (a query parameter failed to parse or
    validate) and ``invalid_path_params`` (a path parameter failed to parse). Other endpoint-specific codes exist; treat
    unknown codes as generic errors of the given HTTP status."""

    request_id: Optional[UUID] = UNSET
    """Unique request ID for support"""


class ErrorErrorDict(TypedDict):
    code: NotRequired[int]
    error: NotRequired[str]
    error_code: NotRequired[str]
    request_id: NotRequired[UUID]
