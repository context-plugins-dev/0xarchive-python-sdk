from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentType(str, Enum):
    """Type of instrument"""

    PERP = "perp"
    SPOT = "spot"

    __str__ = str.__str__


InstrumentTypeOrStr: TypeAlias = Annotated[InstrumentType | str, open_enum_validator(InstrumentType)]
