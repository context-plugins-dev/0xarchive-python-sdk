from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import RFC3339DateTime, Unknown

TimeInput: TypeAlias = Annotated[RFC3339DateTime | int | Unknown, Field(union_mode="left_to_right")]
"""An instant: Unix milliseconds, or an RFC 3339 string such as ``2026-01-01T00:00:00Z`` (encode a ``+`` offset as
``%2B``). An unparsable value answers 400 ``invalid_time_range``."""

TimeInputDict: TypeAlias = RFC3339DateTime | int
