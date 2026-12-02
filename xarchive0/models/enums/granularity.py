from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Granularity(str, Enum):
    _1M = "1m"
    _5M = "5m"
    _15M = "15m"
    _1H = "1h"

    __str__ = str.__str__


GranularityOrStr: TypeAlias = Annotated[Granularity | str, open_enum_validator(Granularity)]
