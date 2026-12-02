from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Interval0XArchiveHip3BuilderPerpsCandlesApi(str, Enum):
    _1M = "1m"
    _5M = "5m"
    _15M = "15m"
    _30M = "30m"
    _1H = "1h"
    _4H = "4h"
    _1D = "1d"
    _1W = "1w"

    __str__ = str.__str__


Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr: TypeAlias = Annotated[
    Interval0XArchiveHip3BuilderPerpsCandlesApi | str, open_enum_validator(Interval0XArchiveHip3BuilderPerpsCandlesApi)
]
