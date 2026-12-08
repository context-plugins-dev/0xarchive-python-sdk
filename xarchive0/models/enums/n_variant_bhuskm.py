from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NVariantBhuskm(int, Enum):
    VALUE_5 = 5
    VALUE_20 = 20
    VALUE_50 = 50
    VALUE_200 = 200

    __str__ = str.__str__


NVariantBhuskmOrInt: TypeAlias = Annotated[NVariantBhuskm | int, open_enum_validator(NVariantBhuskm)]
