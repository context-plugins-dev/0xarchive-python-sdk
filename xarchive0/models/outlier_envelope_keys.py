from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .meta import Meta, MetaDict


class OutlierEnvelopeKeys(SdkBaseModel):
    """Keys added to the default body of the data quality routes and ``/v1/status/coverage``: ``success`` first and
    ``meta.request_id`` last. The rest of the body is unchanged. With ``0xArchive-Version: 2026-10-01`` the body is the
    standard envelope instead, with the route's own object under ``data``."""

    success: Literal[True] = True
    meta: Meta


class OutlierEnvelopeKeysDict(TypedDict):
    success: Literal[True]
    meta: MetaDict
