from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWebhookEventTypeMetric(str, Enum):
    """Value type of the metric. It decides which operators a condition on this metric may use. An ``enum`` metric lists
    its accepted values in ``values``."""

    NUMBER = "number"
    INTEGER = "integer"
    STRING = "string"
    BOOLEAN = "boolean"
    TIMESTAMP = "timestamp"
    ENUM = "enum"

    __str__ = str.__str__


TypeWebhookEventTypeMetricOrStr: TypeAlias = Annotated[
    TypeWebhookEventTypeMetric | str, open_enum_validator(TypeWebhookEventTypeMetric)
]
