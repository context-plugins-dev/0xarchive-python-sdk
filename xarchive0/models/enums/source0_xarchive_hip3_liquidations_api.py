from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source0XarchiveHip3LiquidationsApi(str, Enum):
    """Snapshot storage form used to answer the request. raw means query-time bins over stored fine-grained levels;
    histogram means proportional re-binning of a retained base histogram."""

    RAW = "raw"
    HISTOGRAM = "histogram"

    __str__ = str.__str__


Source0XarchiveHip3LiquidationsApiOrStr: TypeAlias = Annotated[
    Source0XarchiveHip3LiquidationsApi | str, open_enum_validator(Source0XarchiveHip3LiquidationsApi)
]
