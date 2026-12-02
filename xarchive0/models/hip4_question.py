from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Hip4Question(SdkBaseModel):
    """HIP-4 question: multi-choice resolver that groups N binary outcomes under one ballot. One named outcome per
    choice plus a fallback outcome that wins when no named choice resolves."""

    question_id: int
    """Question identifier."""

    name: str
    """Question name as published on-chain (recurring markets use a generic name such as ``Recurring``)."""

    description: str
    """Pipe-delimited question metadata (class, underlying, expiry, price thresholds, period)."""

    fallback_outcome_id: int
    """Outcome ID that resolves Yes when no named outcome does."""

    named_outcome_ids: list[int]
    """Outcome IDs of the named choices grouped under this question."""

    settled_named_outcomes: list[int]
    """Subset of ``named_outcome_ids`` that have already settled."""

    first_seen_at: RFC3339DateTime
    """When this question was first observed by 0xArchive (UTC)."""

    last_updated_at: RFC3339DateTime
    """When this question row was last updated (UTC)."""


class Hip4QuestionDict(TypedDict):
    question_id: int
    name: str
    description: str
    fallback_outcome_id: int
    named_outcome_ids: list[int]
    settled_named_outcomes: list[int]
    first_seen_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
