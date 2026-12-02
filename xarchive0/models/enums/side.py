from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side(str, Enum):
    """Book side: B for bid, A for ask"""

    B = "B"
    A = "A"

    __str__ = str.__str__


SideOrStr: TypeAlias = Annotated[Side | str, open_enum_validator(Side)]
