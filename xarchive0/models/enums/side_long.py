from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideLong(str, Enum):
    LONG = "long"
    SHORT = "short"

    __str__ = str.__str__


SideLongOrStr: TypeAlias = Annotated[SideLong | str, open_enum_validator(SideLong)]
