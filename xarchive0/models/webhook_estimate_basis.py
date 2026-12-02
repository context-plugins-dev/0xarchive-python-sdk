from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.mode import ModeOrStr


class WebhookEstimateBasis(SdkBaseModel):
    """How the estimate was produced, so the numbers can be read for what they are."""

    mode: ModeOrStr
    """``exact`` counted every occurrence in the window. ``sampled`` scaled the counts from a capped scan, and the note
    says by how much. ``replayed`` re-ran a windowed rule over history at your own parameters."""

    note: OptionalNullable[str] = UNSET
    """What qualifies the numbers, when anything does."""


class WebhookEstimateBasisDict(TypedDict):
    mode: ModeOrStr
    note: NotRequired[str | None]
