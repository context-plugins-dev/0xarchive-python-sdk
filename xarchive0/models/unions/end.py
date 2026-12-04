from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import RFC3339DateTime, Unknown

End: TypeAlias = Annotated[RFC3339DateTime | int | Unknown, Field(union_mode="left_to_right")]

EndDict: TypeAlias = RFC3339DateTime | int
