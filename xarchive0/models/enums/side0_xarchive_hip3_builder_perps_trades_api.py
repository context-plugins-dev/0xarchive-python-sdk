from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveHip3BuilderPerpsTradesApi(str, Enum):
    """Trade side: 'B' (buy) or 'A' (sell/ask)"""

    A = "A"
    B = "B"

    __str__ = str.__str__


Side0XarchiveHip3BuilderPerpsTradesApiOrStr: TypeAlias = Annotated[
    Side0XarchiveHip3BuilderPerpsTradesApi | str, open_enum_validator(Side0XarchiveHip3BuilderPerpsTradesApi)
]
