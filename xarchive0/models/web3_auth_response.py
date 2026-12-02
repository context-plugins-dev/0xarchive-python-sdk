from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .web3_user_info import Web3UserInfo, Web3UserInfoDict


class Web3AuthResponse(SdkBaseModel):
    """Successful SIWE verification response for an existing wallet account. The route also sets auth cookies for
    browser/session flows."""

    success: bool
    user: Web3UserInfo
    is_new_user: Literal["False"] = "False"
    """Always false. SIWE verification does not create wallet accounts."""


class Web3AuthResponseDict(TypedDict):
    success: bool
    user: Web3UserInfoDict
    is_new_user: Literal["False"]
