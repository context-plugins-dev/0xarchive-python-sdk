from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..default_shape_get_incident import DefaultShapeGetIncident, DefaultShapeGetIncidentDict
from ..version20261001_get_incident import Version20261001GetIncident, Version20261001GetIncidentDict

V1DataQualityIncidentsResponseGetIncident: TypeAlias = Annotated[
    Version20261001GetIncident | DefaultShapeGetIncident | Unknown, Field(union_mode="left_to_right")
]

V1DataQualityIncidentsResponseGetIncidentDict: TypeAlias = Version20261001GetIncidentDict | DefaultShapeGetIncidentDict
