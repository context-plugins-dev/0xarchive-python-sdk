from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .classified_wallet import ClassifiedWallet, ClassifiedWalletDict


class WalletClassifyData(SdkBaseModel):
    """Bulk wallet classification response body."""

    wallets: list[ClassifiedWallet]
    total: int
    """Total wallets matching the filters."""

    date: str
    """Daily snapshot date."""


class WalletClassifyDataDict(TypedDict):
    wallets: list[ClassifiedWalletDict]
    total: int
    date: str
