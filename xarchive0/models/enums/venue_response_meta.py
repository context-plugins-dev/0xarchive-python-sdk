from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VenueResponseMeta(str, Enum):
    """Per-symbol routes: the venue the response describes."""

    HYPERLIQUID = "hyperliquid"
    HIP3 = "hip3"
    HIP4 = "hip4"
    SPOT = "spot"
    LIGHTER = "lighter"
    RH_LIGHTER = "rh-lighter"

    __str__ = str.__str__


VenueResponseMetaOrStr: TypeAlias = Annotated[VenueResponseMeta | str, open_enum_validator(VenueResponseMeta)]
