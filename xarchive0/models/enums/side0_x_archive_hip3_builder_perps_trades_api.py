from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XArchiveHip3BuilderPerpsTradesApi(str, Enum):
    """Trade side: 'B' (buy) or 'A' (sell/ask)"""

    A = "A"
    B = "B"

    __str__ = str.__str__


Side0XArchiveHip3BuilderPerpsTradesApiOrStr: TypeAlias = Annotated[
    Side0XArchiveHip3BuilderPerpsTradesApi | str, open_enum_validator(Side0XArchiveHip3BuilderPerpsTradesApi)
]
