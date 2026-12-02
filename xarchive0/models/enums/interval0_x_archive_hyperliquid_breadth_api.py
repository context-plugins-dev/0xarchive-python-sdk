from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Interval0XArchiveHyperliquidBreadthApi(str, Enum):
    _1M = "1m"
    _5M = "5m"
    _15M = "15m"
    _30M = "30m"
    _1H = "1h"
    _4H = "4h"
    _1D = "1d"

    __str__ = str.__str__


Interval0XArchiveHyperliquidBreadthApiOrStr: TypeAlias = Annotated[
    Interval0XArchiveHyperliquidBreadthApi | str, open_enum_validator(Interval0XArchiveHyperliquidBreadthApi)
]
