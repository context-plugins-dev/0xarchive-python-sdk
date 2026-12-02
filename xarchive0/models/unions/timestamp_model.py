from __future__ import annotations

from typing import TypeAlias

from ...core import RFC3339DateTime

TimestampModel: TypeAlias = int | RFC3339DateTime

TimestampModelDict: TypeAlias = int | RFC3339DateTime
