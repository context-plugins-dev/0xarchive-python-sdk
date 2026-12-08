from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XarchiveHip4OutcomesInstrumentsApi(int, Enum):
    """Side index: 0 = Yes, 1 = No"""

    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


Side0XarchiveHip4OutcomesInstrumentsApiOrInt: TypeAlias = Annotated[
    Side0XarchiveHip4OutcomesInstrumentsApi | int, open_enum_validator(Side0XarchiveHip4OutcomesInstrumentsApi)
]
