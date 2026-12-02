from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Web3ErrorResponseError(SdkBaseModel):
    code: int
    error: str
    error_code: str
    request_id: str


class Web3ErrorResponseErrorDict(TypedDict):
    code: int
    error: str
    error_code: str
    request_id: str
