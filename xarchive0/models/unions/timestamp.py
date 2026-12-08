from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import RFC3339DateTime, Unknown

Timestamp: TypeAlias = Annotated[RFC3339DateTime | int | Unknown, Field(union_mode="left_to_right")]
"""Bucket open time (UTC). By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an RFC 3339
UTC string with millisecond precision, and the integer moves to ``timestamp_ms``."""

TimestampDict: TypeAlias = RFC3339DateTime | int
