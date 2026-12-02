from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XArchiveLighterInstrumentsApi(str, Enum):
    """Market status"""

    ACTIVE = "active"
    INACTIVE = "inactive"
    DELISTED = "delisted"

    __str__ = str.__str__


Status0XArchiveLighterInstrumentsApiOrStr: TypeAlias = Annotated[
    Status0XArchiveLighterInstrumentsApi | str, open_enum_validator(Status0XArchiveLighterInstrumentsApi)
]
