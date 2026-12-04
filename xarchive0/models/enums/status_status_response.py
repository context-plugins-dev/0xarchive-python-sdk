from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStatusResponse(str, Enum):
    """Overall system status"""

    OPERATIONAL = "operational"
    DEGRADED = "degraded"
    OUTAGE = "outage"
    MAINTENANCE = "maintenance"

    __str__ = str.__str__


StatusStatusResponseOrStr: TypeAlias = Annotated[StatusStatusResponse | str, open_enum_validator(StatusStatusResponse)]
