from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side10XArchiveLighterOnRobinhoodChainTradesApi(str, Enum):
    BUY = "buy"
    SELL = "sell"

    __str__ = str.__str__


Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr: TypeAlias = Annotated[
    Side10XArchiveLighterOnRobinhoodChainTradesApi | str,
    open_enum_validator(Side10XArchiveLighterOnRobinhoodChainTradesApi),
]
