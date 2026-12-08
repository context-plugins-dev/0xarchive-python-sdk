from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Exchange0XarchiveSystemApi(str, Enum):
    HYPERLIQUID = "hyperliquid"
    HIP3 = "hip3"
    HIP4 = "hip4"
    SPOT = "spot"
    LIGHTER = "lighter"
    RH_LIGHTER = "rh-lighter"

    __str__ = str.__str__


Exchange0XarchiveSystemApiOrStr: TypeAlias = Annotated[
    Exchange0XarchiveSystemApi | str, open_enum_validator(Exchange0XarchiveSystemApi)
]
