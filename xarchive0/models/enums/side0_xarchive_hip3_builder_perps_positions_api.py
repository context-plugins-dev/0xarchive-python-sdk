from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveHip3BuilderPerpsPositionsApi(str, Enum):
    LONG = "long"
    SHORT = "short"

    __str__ = str.__str__


Side0XarchiveHip3BuilderPerpsPositionsApiOrStr: TypeAlias = Annotated[
    Side0XarchiveHip3BuilderPerpsPositionsApi | str, open_enum_validator(Side0XarchiveHip3BuilderPerpsPositionsApi)
]
