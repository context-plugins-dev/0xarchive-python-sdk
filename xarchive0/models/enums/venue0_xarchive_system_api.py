from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Venue0XarchiveSystemApi(str, Enum):
    """Venue, as ``meta.venue`` names it."""

    HYPERLIQUID = "hyperliquid"
    HIP3 = "hip3"
    HIP4 = "hip4"
    SPOT = "spot"
    LIGHTER = "lighter"
    RH_LIGHTER = "rh-lighter"

    __str__ = str.__str__


Venue0XarchiveSystemApiOrStr: TypeAlias = Annotated[
    Venue0XarchiveSystemApi | str, open_enum_validator(Venue0XarchiveSystemApi)
]
