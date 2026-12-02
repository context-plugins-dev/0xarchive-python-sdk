from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XArchiveHip3BuilderPerpsL4OrderBookApi(str, Enum):
    """Book side: B for bid or A for ask."""

    B = "B"
    A = "A"

    __str__ = str.__str__


Side0XArchiveHip3BuilderPerpsL4OrderBookApiOrStr: TypeAlias = Annotated[
    Side0XArchiveHip3BuilderPerpsL4OrderBookApi | str, open_enum_validator(Side0XArchiveHip3BuilderPerpsL4OrderBookApi)
]
