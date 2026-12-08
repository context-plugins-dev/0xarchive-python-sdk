from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class N(int, Enum):
    """The moving average's length in days."""

    VALUE_5 = 5
    VALUE_20 = 20
    VALUE_50 = 50
    VALUE_200 = 200

    __str__ = str.__str__


NOrInt: TypeAlias = Annotated[N | int, open_enum_validator(N)]
