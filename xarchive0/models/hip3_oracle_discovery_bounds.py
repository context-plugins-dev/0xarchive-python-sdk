from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reference_source import ReferenceSourceOrStr
from .unions.timestamp import Timestamp, TimestampDict


class Hip3OracleDiscoveryBounds(SdkBaseModel):
    """Instantaneous HIP-3 discovery bounds derived from the current reference price and max leverage."""

    symbol: str
    """HIP-3 symbol."""

    reference_price: float
    """External price when available, otherwise mark price."""

    reference_source: ReferenceSourceOrStr
    """Price source used for the bounds."""

    max_leverage: int
    """Market max leverage used for the bound fraction."""

    bound_fraction: float
    """Fraction applied on each side of reference_price."""

    lower_bound: float
    """Instantaneous lower discovery bound."""

    upper_bound: float
    """Instantaneous upper discovery bound."""

    block_number: int
    """Source block number."""

    timestamp: Timestamp
    """Source time of the reading. By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an
    RFC 3339 UTC string with millisecond precision, and the integer moves to ``timestamp_ms``."""

    timestamp_ms: Optional[int] = UNSET
    """With ``0xArchive-Version: 2026-10-01`` only: ``timestamp`` as Unix milliseconds."""


class Hip3OracleDiscoveryBoundsDict(TypedDict):
    symbol: str
    reference_price: float
    reference_source: ReferenceSourceOrStr
    max_leverage: int
    bound_fraction: float
    lower_bound: float
    upper_bound: float
    block_number: int
    timestamp: TimestampDict
    timestamp_ms: NotRequired[int]
