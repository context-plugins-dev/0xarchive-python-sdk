from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalGetHyperliquidCvd(str, Enum):
    _1H = "1h"
    _4H = "4h"
    _1D = "1d"
    _1W = "1w"

    __str__ = str.__str__


IntervalGetHyperliquidCvdOrStr: TypeAlias = Annotated[
    IntervalGetHyperliquidCvd | str, open_enum_validator(IntervalGetHyperliquidCvd)
]
