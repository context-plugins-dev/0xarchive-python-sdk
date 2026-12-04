from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideDatum(str, Enum):
    """B = bid, A = ask."""

    B = "B"
    A = "A"

    __str__ = str.__str__


SideDatumOrStr: TypeAlias = Annotated[SideDatum | str, open_enum_validator(SideDatum)]
