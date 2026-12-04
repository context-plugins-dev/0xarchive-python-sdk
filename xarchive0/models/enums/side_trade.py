from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideTrade(str, Enum):
    """Trade side: 'B' (buy) or 'A' (sell/ask)"""

    A = "A"
    B = "B"

    __str__ = str.__str__


SideTradeOrStr: TypeAlias = Annotated[SideTrade | str, open_enum_validator(SideTrade)]
