from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """How the rows were produced: ``snapshot`` (live or hourly snapshot), ``reconstructed`` (as-of state between
    snapshots), or ``changes`` (change log)."""

    SNAPSHOT = "snapshot"
    RECONSTRUCTED = "reconstructed"
    CHANGES = "changes"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
