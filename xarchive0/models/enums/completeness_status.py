from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompletenessStatus(str, Enum):
    MET = "met"
    MISSED = "missed"

    __str__ = str.__str__


CompletenessStatusOrStr: TypeAlias = Annotated[CompletenessStatus | str, open_enum_validator(CompletenessStatus)]
