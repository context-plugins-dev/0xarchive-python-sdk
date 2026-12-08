from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction(str, Enum):
    """``received`` or ``paid``, following the sign of ``funding_amount``; ``none`` when the payment rounds to zero."""

    RECEIVED = "received"
    PAID = "paid"
    NONE = "none"

    __str__ = str.__str__


DirectionOrStr: TypeAlias = Annotated[Direction | str, open_enum_validator(Direction)]
