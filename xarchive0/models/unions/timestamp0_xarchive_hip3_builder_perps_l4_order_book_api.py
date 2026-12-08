from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import RFC3339DateTime, Unknown

Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApi: TypeAlias = Annotated[
    RFC3339DateTime | None | int | Unknown, Field(union_mode="left_to_right")
]
"""Queue-join time: when the order joined the queue at its price. By default an integer, Unix milliseconds. ``0`` when
unknown. With ``0xArchive-Version: 2026-10-01`` an RFC 3339 UTC string with millisecond precision (``null`` when
unknown), and the integer moves to ``timestamp_ms``."""

Timestamp0XarchiveHip3BuilderPerpsL4OrderBookApiDict: TypeAlias = RFC3339DateTime | None | int
