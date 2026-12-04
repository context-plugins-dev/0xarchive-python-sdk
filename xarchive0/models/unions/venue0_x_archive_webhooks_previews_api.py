from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Venue0XArchiveWebhooksPreviewsApi: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Venue or venues to match, from the event type's ``venues`` list. Accepts a single string, a pipe separated string or
a list. Omit to match every covered venue."""

Venue0XArchiveWebhooksPreviewsApiDict: TypeAlias = str | list[str]
