from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XArchiveVersion0(str, Enum):
    _2026_10_01 = "2026-10-01"

    __str__ = str.__str__


XArchiveVersion0OrStr: TypeAlias = Annotated[XArchiveVersion0 | str, open_enum_validator(XArchiveVersion0)]
