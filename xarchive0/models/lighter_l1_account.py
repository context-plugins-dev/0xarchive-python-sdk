from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class LighterL1Account(SdkBaseModel):
    account_index: str
    """Lighter account index as a string."""

    account_type: int
    """Lighter account type as reported by Lighter."""

    first_seen: RFC3339DateTime | None
    """First time the account was seen."""


class LighterL1AccountDict(TypedDict):
    account_index: str
    account_type: int
    first_seen: RFC3339DateTime | None
