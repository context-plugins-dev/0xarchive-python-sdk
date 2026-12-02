from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side20XArchiveHyperliquidSpotApi(str, Enum):
    """B = bid, A = ask."""

    B = "B"
    A = "A"

    __str__ = str.__str__


Side20XArchiveHyperliquidSpotApiOrStr: TypeAlias = Annotated[
    Side20XArchiveHyperliquidSpotApi | str, open_enum_validator(Side20XArchiveHyperliquidSpotApi)
]
