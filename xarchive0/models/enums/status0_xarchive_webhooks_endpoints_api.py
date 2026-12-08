from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XarchiveWebhooksEndpointsApi(str, Enum):
    """``active`` is serving. ``auto_disabled`` means a long run of failed deliveries switched it off; bring it back
    with the enable route, which also resets the failure count. ``disabled`` is reserved."""

    ACTIVE = "active"
    DISABLED = "disabled"
    AUTO_DISABLED = "auto_disabled"

    __str__ = str.__str__


Status0XarchiveWebhooksEndpointsApiOrStr: TypeAlias = Annotated[
    Status0XarchiveWebhooksEndpointsApi | str, open_enum_validator(Status0XarchiveWebhooksEndpointsApi)
]
