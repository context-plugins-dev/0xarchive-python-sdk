from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalGetHip3Cvd(str, Enum):
    _1H = "1h"
    _4H = "4h"
    _1D = "1d"
    _1W = "1w"

    __str__ = str.__str__


IntervalGetHip3CvdOrStr: TypeAlias = Annotated[IntervalGetHip3Cvd | str, open_enum_validator(IntervalGetHip3Cvd)]
