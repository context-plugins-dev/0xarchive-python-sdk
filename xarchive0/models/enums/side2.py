from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side2(str, Enum):
    LONG = "long"
    SHORT = "short"

    __str__ = str.__str__


Side2OrStr: TypeAlias = Annotated[Side2 | str, open_enum_validator(Side2)]
