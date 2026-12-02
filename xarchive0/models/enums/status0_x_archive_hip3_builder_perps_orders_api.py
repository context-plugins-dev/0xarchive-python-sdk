from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XArchiveHip3BuilderPerpsOrdersApi(str, Enum):
    OPEN = "open"
    FILLED = "filled"
    CANCELED = "canceled"
    TRIGGERED = "triggered"
    FORCE_CANCELED = "force_canceled"

    __str__ = str.__str__


Status0XArchiveHip3BuilderPerpsOrdersApiOrStr: TypeAlias = Annotated[
    Status0XArchiveHip3BuilderPerpsOrdersApi | str, open_enum_validator(Status0XArchiveHip3BuilderPerpsOrdersApi)
]
