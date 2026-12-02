from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side10XArchiveHyperliquidSpotApi(str, Enum):
    """Trade side: 'B' (buy) or 'A' (sell/ask)"""

    A = "A"
    B = "B"

    __str__ = str.__str__


Side10XArchiveHyperliquidSpotApiOrStr: TypeAlias = Annotated[
    Side10XArchiveHyperliquidSpotApi | str, open_enum_validator(Side10XArchiveHyperliquidSpotApi)
]
