from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveLighterL3OrderBookApi(str, Enum):
    """Book side."""

    BID = "bid"
    ASK = "ask"

    __str__ = str.__str__


Side0XarchiveLighterL3OrderBookApiOrStr: TypeAlias = Annotated[
    Side0XarchiveLighterL3OrderBookApi | str, open_enum_validator(Side0XarchiveLighterL3OrderBookApi)
]
