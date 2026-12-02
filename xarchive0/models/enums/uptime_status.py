from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UptimeStatus(str, Enum):
    MET = "met"
    MISSED = "missed"

    __str__ = str.__str__


UptimeStatusOrStr: TypeAlias = Annotated[UptimeStatus | str, open_enum_validator(UptimeStatus)]
