from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ReplayWindow(SdkBaseModel):
    """The gap as a window to re-read for yourself."""

    start: OptionalNullable[RFC3339DateTime] = UNSET
    """Window start."""

    end: OptionalNullable[RFC3339DateTime] = UNSET
    """Window end."""


class ReplayWindowDict(TypedDict):
    start: NotRequired[RFC3339DateTime | None]
    end: NotRequired[RFC3339DateTime | None]
