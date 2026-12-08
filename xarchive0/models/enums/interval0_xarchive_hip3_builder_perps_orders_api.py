from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Interval0XarchiveHip3BuilderPerpsOrdersApi(str, Enum):
    _1M = "1m"
    _5M = "5m"
    _15M = "15m"
    _1H = "1h"

    __str__ = str.__str__


Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr: TypeAlias = Annotated[
    Interval0XarchiveHip3BuilderPerpsOrdersApi | str, open_enum_validator(Interval0XarchiveHip3BuilderPerpsOrdersApi)
]
