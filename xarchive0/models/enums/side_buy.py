from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideBuy(str, Enum):
    BUY = "buy"
    SELL = "sell"

    __str__ = str.__str__


SideBuyOrStr: TypeAlias = Annotated[SideBuy | str, open_enum_validator(SideBuy)]
