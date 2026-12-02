from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.op import OpOrStr


class WebhookSubscriptionCondition(SdkBaseModel):
    """One condition on an event metric. The operator vocabulary is grouped by the metric's type; see ``operators`` on
    the event type."""

    metric: str
    """A metric declared by the event type."""

    op: OpOrStr
    """Comparison to apply. Symbol spellings such as ``>=`` are accepted on the way in and stored in the canonical
    spelling shown here."""

    value: Optional[Any] = UNSET
    """What to compare against. A number, string, boolean or RFC 3339 timestamp for a single value comparison; a two
    entry ``[low, high]`` list for ``between`` and ``not_between``; a non-empty list for ``in`` and ``not_in``. Omitted
    for ``is_empty`` and ``is_not_empty``."""


class WebhookSubscriptionConditionDict(TypedDict):
    metric: str
    op: OpOrStr
    value: NotRequired[Any]
