from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .web3_api_key import Web3ApiKey, Web3ApiKeyDict


class Web3KeysResponse(SdkBaseModel):
    keys: Optional[list[Web3ApiKey]] = UNSET
    wallet_address: Optional[str] = UNSET
    """The wallet address"""


class Web3KeysResponseDict(TypedDict):
    keys: NotRequired[list[Web3ApiKeyDict]]
    wallet_address: NotRequired[str]
