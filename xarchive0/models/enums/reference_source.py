from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReferenceSource(str, Enum):
    """Price source used for the bounds."""

    EXTERNAL = "external"
    MARK = "mark"

    __str__ = str.__str__


ReferenceSourceOrStr: TypeAlias = Annotated[ReferenceSource | str, open_enum_validator(ReferenceSource)]
