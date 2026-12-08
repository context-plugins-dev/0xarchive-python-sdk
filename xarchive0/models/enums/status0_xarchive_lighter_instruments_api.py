from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XarchiveLighterInstrumentsApi(str, Enum):
    """Market status"""

    ACTIVE = "active"
    INACTIVE = "inactive"
    DELISTED = "delisted"

    __str__ = str.__str__


Status0XarchiveLighterInstrumentsApiOrStr: TypeAlias = Annotated[
    Status0XarchiveLighterInstrumentsApi | str, open_enum_validator(Status0XarchiveLighterInstrumentsApi)
]
