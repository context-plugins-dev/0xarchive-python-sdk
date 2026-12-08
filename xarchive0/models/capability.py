from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.cadence import CadenceOrStr
from .enums.venue0_xarchive_system_api import Venue0XarchiveSystemApiOrStr


class Capability(SdkBaseModel):
    """One venue and datatype the API serves: its REST routes, WebSocket channels, live and replay availability, the
    first served instant, cadence, page limit and accepted intervals."""

    venue: Venue0XarchiveSystemApiOrStr
    """Venue, as ``meta.venue`` names it."""

    datatype: str
    """Datatype identifier, stable across venues (for example ``l2_orderbook``, ``l2_full_depth``, ``l4_diffs``,
    ``l4_orders``, ``trades``, ``candles``, ``funding``, ``oi``, ``liquidations``, ``order_flow``, ``positions``). New
    datatypes can be added; treat unknown values as opaque."""

    rest_routes: list[str]
    """REST route templates that serve the datatype on this venue."""

    ws_channels: list[str]
    """WebSocket channels for this venue and datatype. Empty when the datatype is REST only."""

    live: bool
    """A WebSocket subscription streams it live."""

    replay: bool
    """A WebSocket replay serves its history."""

    available_from: RFC3339DateTime | None
    """First served instant, RFC 3339 UTC with milliseconds. Null where the datatype has no venue-wide floor;
    ``/v1/symbols`` gives per-symbol coverage."""

    cadence: CadenceOrStr
    """``event``: one row per exchange event. ``snapshot``: periodic state. ``sample``: periodic metric readings.
    ``interval``: buckets of the ``interval`` parameter. ``reference``: catalog data."""

    page_limit: int | None
    """Largest ``limit`` one page accepts. Null when the route is not paged."""

    intervals: list[str]
    """Values ``interval`` accepts. Empty when the datatype has no ``interval`` parameter."""

    notes: str | None
    """Venue-specific notes, for example replay behaviour or a policy floor."""


class CapabilityDict(TypedDict):
    venue: Venue0XarchiveSystemApiOrStr
    datatype: str
    rest_routes: list[str]
    ws_channels: list[str]
    live: bool
    replay: bool
    available_from: RFC3339DateTime | None
    cadence: CadenceOrStr
    page_limit: int | None
    intervals: list[str]
    notes: str | None
