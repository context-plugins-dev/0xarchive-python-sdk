from __future__ import annotations

from typing import TypeAlias

from ...core import RFC3339DateTime

Timestamp1: TypeAlias = int | RFC3339DateTime
"""Liquidation time. By default an integer, Unix milliseconds. With ``0xArchive-Version: 2026-10-01`` an RFC 3339 UTC
string with millisecond precision, and the integer moves to ``timestamp_ms``."""

Timestamp1Dict: TypeAlias = int | RFC3339DateTime
