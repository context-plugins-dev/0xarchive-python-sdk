from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source0XArchiveLighterOnRobinhoodChainTradesApi(str, Enum):
    """Row provenance: 'bucket' = canonical (finalized by the daily reconcile of the deployment's published trade
    history), 'ws' = preliminary real-time capture"""

    BUCKET = "bucket"
    WS = "ws"

    __str__ = str.__str__


Source0XArchiveLighterOnRobinhoodChainTradesApiOrStr: TypeAlias = Annotated[
    Source0XArchiveLighterOnRobinhoodChainTradesApi | str,
    open_enum_validator(Source0XArchiveLighterOnRobinhoodChainTradesApi),
]
