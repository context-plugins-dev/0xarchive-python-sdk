from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderType(str, Enum):
    LIMIT = "limit"
    TRIGGER = "trigger"
    TPSL = "tpsl"

    __str__ = str.__str__


OrderTypeOrStr: TypeAlias = Annotated[OrderType | str, open_enum_validator(OrderType)]
