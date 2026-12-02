from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.instrument_type import InstrumentTypeOrStr


class Instrument(SdkBaseModel):
    """Trading instrument specification (Hyperliquid)"""

    name: str
    """Instrument symbol"""

    sz_decimals: int
    """Size decimal precision"""

    max_leverage: OptionalNullable[int] = UNSET
    """Maximum leverage allowed"""

    only_isolated: OptionalNullable[bool] = UNSET
    """If true, only isolated margin mode is allowed"""

    instrument_type: OptionalNullable[InstrumentTypeOrStr] = UNSET
    """Type of instrument"""

    is_active: bool
    """Whether the instrument is currently tradeable"""


class InstrumentDict(TypedDict):
    name: str
    sz_decimals: int
    max_leverage: NotRequired[int | None]
    only_isolated: NotRequired[bool | None]
    instrument_type: NotRequired[InstrumentTypeOrStr | None]
    is_active: bool
