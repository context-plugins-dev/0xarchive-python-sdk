from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatencyClass(str, Enum):
    """Rough delivery latency for the type, measured from the occurrence to the first delivery attempt."""

    SECONDS = "seconds"
    MINUTES = "minutes"

    __str__ = str.__str__


LatencyClassOrStr: TypeAlias = Annotated[LatencyClass | str, open_enum_validator(LatencyClass)]
