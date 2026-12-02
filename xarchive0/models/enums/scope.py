from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """Who the event is about. ``public`` is market wide, ``user`` is your own account and platform activity, and
    ``addresses`` reports only on wallets on your watched list."""

    PUBLIC = "public"
    USER = "user"
    ADDRESSES = "addresses"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
