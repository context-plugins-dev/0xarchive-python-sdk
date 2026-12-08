from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XarchiveWebhooksSubscriptionsApi(str, Enum):
    """``active`` is serving. ``auto_paused`` means delivery was paused for you and nothing is being sent; it stays
    paused until you resume it."""

    ACTIVE = "active"
    AUTO_PAUSED = "auto_paused"

    __str__ = str.__str__


Status0XarchiveWebhooksSubscriptionsApiOrStr: TypeAlias = Annotated[
    Status0XarchiveWebhooksSubscriptionsApi | str, open_enum_validator(Status0XarchiveWebhooksSubscriptionsApi)
]
