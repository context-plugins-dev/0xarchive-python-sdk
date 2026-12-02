from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XArchiveLighterL3OrderBookApi(str, Enum):
    """Book side."""

    BID = "bid"
    ASK = "ask"

    __str__ = str.__str__


Side0XArchiveLighterL3OrderBookApiOrStr: TypeAlias = Annotated[
    Side0XArchiveLighterL3OrderBookApi | str, open_enum_validator(Side0XArchiveLighterL3OrderBookApi)
]
