from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type1 import Type1OrStr


class WebhookEventTypeMetric(SdkBaseModel):
    """A metric an event carries, and therefore a metric a subscription condition may be written against."""

    type_: Optional[Type1OrStr] = Field(default=UNSET, alias="type")
    """Value type of the metric. It decides which operators a condition on this metric may use. An ``enum`` metric lists
    its accepted values in ``values``."""

    unit: Optional[str] = UNSET
    """Unit the metric is expressed in, when it has one."""

    values: Optional[list[str]] = UNSET
    """Accepted values of an ``enum`` metric. Conditions are checked against this list."""

    description: Optional[str] = UNSET
    """What the metric measures, including when it is null."""


class WebhookEventTypeMetricDict(TypedDict):
    type_: NotRequired[Type1OrStr]
    unit: NotRequired[str]
    values: NotRequired[list[str]]
    description: NotRequired[str]
