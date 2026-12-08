from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_list_incidents import DefaultShapeListIncidents, DefaultShapeListIncidentsDict
from ..version20261001_list_incidents import Version20261001ListIncidents, Version20261001ListIncidentsDict

V1DataQualityIncidentsResponse: TypeAlias = Annotated[
    Version20261001ListIncidents | DefaultShapeListIncidents | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityIncidentsResponseDict: TypeAlias = Version20261001ListIncidentsDict | DefaultShapeListIncidentsDict
