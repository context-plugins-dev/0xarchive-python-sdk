from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Cadence(str, Enum):
    """``event``: one row per exchange event. ``snapshot``: periodic state. ``sample``: periodic metric readings.
    ``interval``: buckets of the ``interval`` parameter. ``reference``: catalog data."""

    EVENT = "event"
    SNAPSHOT = "snapshot"
    SAMPLE = "sample"
    INTERVAL = "interval"
    REFERENCE = "reference"

    __str__ = str.__str__


CadenceOrStr: TypeAlias = Annotated[Cadence | str, open_enum_validator(Cadence)]
