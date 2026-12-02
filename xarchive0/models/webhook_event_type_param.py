from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class WebhookEventTypeParam(SdkBaseModel):
    """A tunable parameter declared by an event type. Values sent under ``params`` are validated against this
    declaration, and any declared parameter left unset is stored at its default."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Value type the parameter accepts."""

    unit: Optional[str] = UNSET
    """Unit the value is expressed in, when it has one."""

    default: Optional[Any] = UNSET
    """Value used when the parameter is not supplied."""

    min: Optional[float] = UNSET
    """Lowest accepted value, when the parameter is bounded below."""

    max: Optional[float] = UNSET
    """Highest accepted value, when the parameter is bounded above."""

    enum: Optional[list[Any]] = UNSET
    """Accepted values, when the parameter is a fixed choice."""

    description: Optional[str] = UNSET
    """What the parameter changes."""


class WebhookEventTypeParamDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    unit: NotRequired[str]
    default: NotRequired[Any]
    min: NotRequired[float]
    max: NotRequired[float]
    enum: NotRequired[list[Any]]
    description: NotRequired[str]
