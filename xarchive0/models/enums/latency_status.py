from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatencyStatus(str, Enum):
    MET = "met"
    MISSED = "missed"

    __str__ = str.__str__


LatencyStatusOrStr: TypeAlias = Annotated[LatencyStatus | str, open_enum_validator(LatencyStatus)]
