from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BreadthCounts(SdkBaseModel):
    """Auditable counts behind an aggregate HIP-3 breadth snapshot."""

    candidates: int
    """Candidate instruments considered for the snapshot."""

    eligible: int
    """Eligible instruments included in the headline percentage."""

    above: int
    """Eligible instruments trading above their current UTC-session VWAP."""

    at: int
    """Eligible instruments at their current UTC-session VWAP."""

    below: int
    """Eligible instruments trading below their current UTC-session VWAP."""

    excluded_no_session_volume: int
    """Candidates excluded because the current UTC session has no qualifying volume."""

    excluded_stale_price: int
    """Candidates excluded because their price was stale."""


class BreadthCountsDict(TypedDict):
    candidates: int
    eligible: int
    above: int
    at: int
    below: int
    excluded_no_session_volume: int
    excluded_stale_price: int
