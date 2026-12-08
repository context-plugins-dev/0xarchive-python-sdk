from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape import DefaultShape, DefaultShapeDict
from ..version20261001 import Version20261001, Version20261001Dict

V1DataQualityStatusResponse: TypeAlias = Annotated[
    Version20261001 | DefaultShape | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityStatusResponseDict: TypeAlias = Version20261001Dict | DefaultShapeDict
