from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiffType(str, Enum):
    """new = order joined the book, update = resting size changed, remove = filled or canceled."""

    NEW = "new"
    UPDATE = "update"
    REMOVE = "remove"

    __str__ = str.__str__


DiffTypeOrStr: TypeAlias = Annotated[DiffType | str, open_enum_validator(DiffType)]
