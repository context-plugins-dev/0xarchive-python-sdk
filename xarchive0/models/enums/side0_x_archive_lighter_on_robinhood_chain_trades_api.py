from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XArchiveLighterOnRobinhoodChainTradesApi(str, Enum):
    """Trade side of the account this row belongs to: 'B' (buy) or 'A' (sell/ask)"""

    A = "A"
    B = "B"

    __str__ = str.__str__


Side0XArchiveLighterOnRobinhoodChainTradesApiOrStr: TypeAlias = Annotated[
    Side0XArchiveLighterOnRobinhoodChainTradesApi | str,
    open_enum_validator(Side0XArchiveLighterOnRobinhoodChainTradesApi),
]
