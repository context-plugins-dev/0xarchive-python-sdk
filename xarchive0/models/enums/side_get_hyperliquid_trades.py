from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideGetHyperliquidTrades(str, Enum):
    BUY = "buy"
    SELL = "sell"

    __str__ = str.__str__


SideGetHyperliquidTradesOrStr: TypeAlias = Annotated[
    SideGetHyperliquidTrades | str, open_enum_validator(SideGetHyperliquidTrades)
]
