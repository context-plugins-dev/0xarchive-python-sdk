from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveHip3LiquidationsApi(str, Enum):
    BID = "bid"
    ASK = "ask"
    BUY = "buy"
    SELL = "sell"
    B = "B"
    A = "A"

    __str__ = str.__str__


Side0XarchiveHip3LiquidationsApiOrStr: TypeAlias = Annotated[
    Side0XarchiveHip3LiquidationsApi | str, open_enum_validator(Side0XarchiveHip3LiquidationsApi)
]
