from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WebhookPreviewWindow(SdkBaseModel):
    """The window a preview vouches for. It can start later than the one that was asked for when a scan reached its row
    cap."""

    from_: RFC3339DateTime = Field(alias="from")
    """Start of the window the answer covers."""

    to: RFC3339DateTime
    """End of the window, which is the moment of the request."""


class WebhookPreviewWindowDict(TypedDict):
    from_: RFC3339DateTime
    to: RFC3339DateTime
