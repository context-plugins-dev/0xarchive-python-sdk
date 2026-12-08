from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantTklmja(str, Enum):
    OPERATIONAL = "operational"
    DEGRADED = "degraded"
    OUTAGE = "outage"
    MAINTENANCE = "maintenance"

    __str__ = str.__str__


StatusVariantTklmjaOrStr: TypeAlias = Annotated[StatusVariantTklmja | str, open_enum_validator(StatusVariantTklmja)]
