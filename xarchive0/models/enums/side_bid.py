from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideBid(str, Enum):
    BID = "bid"
    ASK = "ask"
    BUY = "buy"
    SELL = "sell"
    B = "B"
    A = "A"

    __str__ = str.__str__


SideBidOrStr: TypeAlias = Annotated[SideBid | str, open_enum_validator(SideBid)]
