from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Value type the parameter accepts."""

    INTEGER = "integer"
    NUMBER = "number"
    STRING = "string"
    ARRAY_OF_NUMBER = "array_of_number"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
