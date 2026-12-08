from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveHip3BuilderPerpsOrdersApi(str, Enum):
    """``B`` (buy) or ``A`` (sell)."""

    B = "B"
    A = "A"

    __str__ = str.__str__


Side0XarchiveHip3BuilderPerpsOrdersApiOrStr: TypeAlias = Annotated[
    Side0XarchiveHip3BuilderPerpsOrdersApi | str, open_enum_validator(Side0XarchiveHip3BuilderPerpsOrdersApi)
]
