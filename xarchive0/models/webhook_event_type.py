from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cost_floor import CostFloor, CostFloorDict
from .enums.latency_class import LatencyClassOrStr
from .enums.scope import ScopeOrStr
from .webhook_event_type_metric import WebhookEventTypeMetric, WebhookEventTypeMetricDict
from .webhook_event_type_param import WebhookEventTypeParam, WebhookEventTypeParamDict


class WebhookEventType(SdkBaseModel):
    """One entry in the served webhook event catalog. Subscriptions are validated against this declaration, so it is the
    authority on the filters, parameters and metrics an event type accepts."""

    type_: str = Field(alias="type")
    """Event type identifier. Send this as ``event_type`` when creating a subscription."""

    schema_version: int
    """Version of the delivered payload shape for this event type."""

    live: bool
    """True when the type accepts subscriptions. A type that is published but not yet live is refused at create time."""

    scope: ScopeOrStr
    """Who the event is about. ``public`` is market wide, ``user`` is your own account and platform activity, and
    ``addresses`` reports only on wallets on your watched list."""

    venues: list[str]
    """Venues the type covers. Empty when the type is not venue scoped."""

    filters: list[str]
    """Filter keys the subscription config accepts for this type. A key that is not listed here is refused rather than
    ignored."""

    params: dict[str, WebhookEventTypeParam]
    """Tunable parameters, keyed by parameter name."""

    metrics: dict[str, WebhookEventTypeMetric]
    """Metrics carried by the event, keyed by metric name. A condition may only reference a metric declared here."""

    cost_floor: CostFloor | None
    """The smallest occurrence this type reports at all, below which nothing is detected. Null when the type has no
    floor."""

    latency_class: LatencyClassOrStr
    """Rough delivery latency for the type, measured from the occurrence to the first delivery attempt."""

    description: str
    """What the event reports and what one occurrence means."""

    filters_example: dict[str, Any]
    """A worked example of a config for this type."""

    operators: dict[str, Any]
    """Operator vocabulary, grouped: ``number`` (metric types ``number`` and ``integer``), ``text`` (``string`` and
    ``enum``), ``boolean``, ``timestamp``, and ``any``, which applies to every metric. A condition on a metric may use
    the operators of its group or of ``any``."""


class WebhookEventTypeDict(TypedDict):
    type_: str
    schema_version: int
    live: bool
    scope: ScopeOrStr
    venues: list[str]
    filters: list[str]
    params: dict[str, WebhookEventTypeParamDict]
    metrics: dict[str, WebhookEventTypeMetricDict]
    cost_floor: CostFloorDict | None
    latency_class: LatencyClassOrStr
    description: str
    filters_example: dict[str, Any]
    operators: dict[str, Any]
