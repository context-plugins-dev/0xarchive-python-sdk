from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .unions.timestamp import Timestamp, TimestampDict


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

    timestamp: Timestamp
    """Source time of the reading. By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an
    RFC 3339 UTC string with millisecond precision, and the integer moves to ``timestamp_ms``."""

    timestamp_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``timestamp`` as Unix milliseconds."""


class Hip3OracleExternalPriceDict(TypedDict):
    symbol: str
    external_price: NotRequired[float | None]
    mark_price: NotRequired[float | None]
    block_number: int
    timestamp: TimestampDict
    timestamp_ms: NotRequired[int]
