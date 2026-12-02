from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Continuity(str, Enum):
    """``ok`` when ``start_position`` continues the previous leg exactly, ``inferred`` when it was bridged,
    ``first_seen`` for the first leg recorded for the account and market, ``quarantined`` when the chain is broken and
    the leg is held out of position state."""

    OK = "ok"
    INFERRED = "inferred"
    FIRST_SEEN = "first_seen"
    QUARANTINED = "quarantined"

    __str__ = str.__str__


ContinuityOrStr: TypeAlias = Annotated[Continuity | str, open_enum_validator(Continuity)]
