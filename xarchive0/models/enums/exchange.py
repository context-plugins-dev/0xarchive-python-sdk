from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Exchange(str, Enum):
    HYPERLIQUID = "hyperliquid"
    LIGHTER = "lighter"
    HIP3 = "hip3"
    SPOT = "spot"
    HIP4 = "hip4"

    __str__ = str.__str__


ExchangeOrStr: TypeAlias = Annotated[Exchange | str, open_enum_validator(Exchange)]
