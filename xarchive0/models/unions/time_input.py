from __future__ import annotations

from typing import TypeAlias

from ...core import RFC3339DateTime

TimeInput: TypeAlias = int | RFC3339DateTime
"""An instant: Unix milliseconds, or an RFC 3339 string such as ``2026-01-01T00:00:00Z`` (encode a ``+`` offset as
``%2B``). An unparsable value answers 400 ``invalid_time_range``."""

TimeInputDict: TypeAlias = int | RFC3339DateTime
