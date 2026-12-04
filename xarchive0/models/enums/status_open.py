from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOpen(str, Enum):
    OPEN = "open"
    INVESTIGATING = "investigating"
    IDENTIFIED = "identified"
    MONITORING = "monitoring"
    RESOLVED = "resolved"

    __str__ = str.__str__


StatusOpenOrStr: TypeAlias = Annotated[StatusOpen | str, open_enum_validator(StatusOpen)]
