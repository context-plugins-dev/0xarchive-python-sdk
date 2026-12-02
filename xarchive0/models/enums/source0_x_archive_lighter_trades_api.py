from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source0XArchiveLighterTradesApi(str, Enum):
    """Row provenance: 'bucket' = canonical (finalized by the daily Lighter Foundation reconcile), 'ws' = preliminary
    real-time capture"""

    BUCKET = "bucket"
    WS = "ws"

    __str__ = str.__str__


Source0XArchiveLighterTradesApiOrStr: TypeAlias = Annotated[
    Source0XArchiveLighterTradesApi | str, open_enum_validator(Source0XArchiveLighterTradesApi)
]
