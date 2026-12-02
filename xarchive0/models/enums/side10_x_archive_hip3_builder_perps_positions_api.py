from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side10XArchiveHip3BuilderPerpsPositionsApi(str, Enum):
    """Position side."""

    LONG = "long"
    SHORT = "short"

    __str__ = str.__str__


Side10XArchiveHip3BuilderPerpsPositionsApiOrStr: TypeAlias = Annotated[
    Side10XArchiveHip3BuilderPerpsPositionsApi | str, open_enum_validator(Side10XArchiveHip3BuilderPerpsPositionsApi)
]
