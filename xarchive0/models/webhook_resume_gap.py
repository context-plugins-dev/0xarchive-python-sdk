from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .replay_window import ReplayWindow, ReplayWindowDict


class WebhookResumeGap(SdkBaseModel):
    """The window a resume just closed. Nothing is buffered while a rule is paused, so this describes what was missed
    rather than replaying it."""

    paused_at: RFC3339DateTime | None
    """Start of the gap."""

    resumed_at: RFC3339DateTime | None
    """End of the gap."""

    replay_window: ReplayWindow
    """The gap as a window to re-read for yourself."""

    reason: OptionalNullable[str] = UNSET
    """Cause of the pause that was cleared. Null on a bulk resume whose rules were paused for more than one reason; each
    rule then carries its own."""

    reasons: Optional[list[str]] = UNSET
    """Distinct causes across the resumed rules. Present on a bulk resume only."""

    pause_message: OptionalNullable[str] = UNSET
    """The cause in plain words."""

    suppressed_count: OptionalNullable[int] = UNSET
    """Matches suppressed inside the window. Null when the rules were address scoped, because a paused address scoped
    rule is left out of the scan entirely and its occurrences were never looked at."""

    counted: bool
    """Whether anything inside the window was counted. False means the count is null because nothing was looked at, not
    because nothing happened."""

    suppressed_first_at: OptionalNullable[RFC3339DateTime] = UNSET
    """First suppressed match inside the window."""

    suppressed_last_at: OptionalNullable[RFC3339DateTime] = UNSET
    """Most recent suppressed match inside the window."""

    uncounted_subscriptions: Optional[int] = UNSET
    """How many of the resumed rules were address scoped, and therefore not counted. Present on a bulk resume only."""

    note: str
    """What can and cannot be recovered for the window, and how."""


class WebhookResumeGapDict(TypedDict):
    paused_at: RFC3339DateTime | None
    resumed_at: RFC3339DateTime | None
    replay_window: ReplayWindowDict
    reason: NotRequired[str | None]
    reasons: NotRequired[list[str]]
    pause_message: NotRequired[str | None]
    suppressed_count: NotRequired[int | None]
    counted: bool
    suppressed_first_at: NotRequired[RFC3339DateTime | None]
    suppressed_last_at: NotRequired[RFC3339DateTime | None]
    uncounted_subscriptions: NotRequired[int]
    note: str
