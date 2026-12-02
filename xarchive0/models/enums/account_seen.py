from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountSeen(str, Enum):
    """Present only when ``positions`` is empty: ``flat`` (activity is recorded but no position is open), ``never_seen``
    (no recorded activity in the covered history, with ``meta.notice`` and ``meta.coverage_from``), or
    ``outside_coverage`` (the requested instant is before coverage)."""

    FLAT = "flat"
    NEVER_SEEN = "never_seen"
    OUTSIDE_COVERAGE = "outside_coverage"

    __str__ = str.__str__


AccountSeenOrStr: TypeAlias = Annotated[AccountSeen | str, open_enum_validator(AccountSeen)]
