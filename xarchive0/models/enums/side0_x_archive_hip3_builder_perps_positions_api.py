from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XArchiveHip3BuilderPerpsPositionsApi(str, Enum):
    """Side of this account in the trade, exactly as on the trades routes: ``B`` (buy) or ``A`` (sell)."""

    B = "B"
    A = "A"

    __str__ = str.__str__


Side0XArchiveHip3BuilderPerpsPositionsApiOrStr: TypeAlias = Annotated[
    Side0XArchiveHip3BuilderPerpsPositionsApi | str, open_enum_validator(Side0XArchiveHip3BuilderPerpsPositionsApi)
]
