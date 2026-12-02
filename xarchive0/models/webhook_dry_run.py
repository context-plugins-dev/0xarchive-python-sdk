from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook_preview_occurrence import WebhookPreviewOccurrence, WebhookPreviewOccurrenceDict
from .webhook_preview_window import WebhookPreviewWindow, WebhookPreviewWindowDict


class WebhookDryRun(SdkBaseModel):
    """Which occurrences in the requested window a would-be subscription would have delivered. Nothing is stored and no
    delivery is sent."""

    event_type: str
    """Event type that was evaluated."""

    window: WebhookPreviewWindow
    """The window a preview vouches for. It can start later than the one that was asked for when a scan reached its row
    cap."""

    matched: int
    """Occurrences that matched inside the window, before ``limit`` is applied."""

    truncated: bool
    """True when fewer occurrences are returned than matched, or when a scan hit its row cap and the window was
    narrowed."""

    occurrences: list[WebhookPreviewOccurrence]
    """Newest first, at most ``limit``."""

    notes: Optional[list[str]] = UNSET
    """Advisories about the scan, for example a venue that could not be read. Omitted when there are none."""


class WebhookDryRunDict(TypedDict):
    event_type: str
    window: WebhookPreviewWindowDict
    matched: int
    truncated: bool
    occurrences: list[WebhookPreviewOccurrenceDict]
    notes: NotRequired[list[str]]
