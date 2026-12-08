from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi(str, Enum):
    CHECKPOINT = "checkpoint"
    _30S = "30s"
    _10S = "10s"
    _1S = "1s"
    TICK = "tick"

    __str__ = str.__str__


Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr: TypeAlias = Annotated[
    Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi | str,
    open_enum_validator(Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi),
]
