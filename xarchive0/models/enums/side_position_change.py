from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SidePositionChange(str, Enum):
    """Side of this account in the trade, exactly as on the trades routes: ``B`` (buy) or ``A`` (sell)."""

    B = "B"
    A = "A"

    __str__ = str.__str__


SidePositionChangeOrStr: TypeAlias = Annotated[SidePositionChange | str, open_enum_validator(SidePositionChange)]
