from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Hip3OracleExternalPrice(SdkBaseModel):
    """Latest deployer-pushed external and mark price for a HIP-3 market."""

    symbol: str
    """HIP-3 symbol."""

    external_price: OptionalNullable[float] = UNSET
    """Externally derived reference price when available."""

    mark_price: OptionalNullable[float] = UNSET
    """On-chain mark input."""

    block_number: int
    """Source block number."""

    timestamp: int
    """Source timestamp in Unix milliseconds."""


class Hip3OracleExternalPriceDict(TypedDict):
    symbol: str
    external_price: NotRequired[float | None]
    mark_price: NotRequired[float | None]
    block_number: int
    timestamp: int
