from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_tklmja import StatusVariantTklmjaOrStr


class DataTypeStatus(SdkBaseModel):
    """Status of a data type"""

    status: Optional[StatusVariantTklmjaOrStr] = UNSET
    completeness_24h: Optional[float] = UNSET
    """Data completeness over last 24 hours (0-100)"""


class DataTypeStatusDict(TypedDict):
    status: NotRequired[StatusVariantTklmjaOrStr]
    completeness_24h: NotRequired[float]
