from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PositionLeverage(SdkBaseModel):
    """Leverage of a position."""

    type_: str = Field(alias="type")
    """Margin type: ``cross``, ``isolated``, or ``unknown``. On Lighter this is the margin mode of the position."""

    value: str | None
    """Leverage multiple as a decimal string. Null when unknown (Lighter rows and as-of reconstructions)."""


class PositionLeverageDict(TypedDict):
    type_: str
    value: str | None
