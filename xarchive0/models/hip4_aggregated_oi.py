from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class Hip4AggregatedOi(SdkBaseModel):
    """Derived OI display fields combining both sides of a HIP-4 outcome. Currency is always ``USDH`` (Hyperliquid's
    stablecoin). Only populated on ``/outcomes/{outcome_id}`` (detail), NOT on ``/outcomes`` (list)."""

    side0_open_interest_contracts: OptionalNullable[float] = UNSET
    """Latest open-interest contracts for side 0 (Yes)"""

    side1_open_interest_contracts: OptionalNullable[float] = UNSET
    """Latest open-interest contracts for side 1 (No)"""

    outcome_display_open_interest_contracts: OptionalNullable[float] = UNSET
    """Display total: sum of side0 + side1 OI contracts. Use this for outcome-level OI dashboards."""

    paired_set_supply_contracts: OptionalNullable[float] = UNSET
    """Paired-set supply: minimum of side0 and side1 OI contracts. Represents the count of fully collateralized Yes+No
    pairs in circulation."""

    side_supply_parity: OptionalNullable[bool] = UNSET
    """True when side0 OI equals side1 OI within tolerance. Parity should hold for binary outcomes; a sustained false
    value indicates ingestion drift."""

    currency: Literal["USDH"] = "USDH"
    """Notional currency. Always ``USDH`` for HIP-4."""

    as_of: OptionalNullable[RFC3339DateTime] = UNSET
    """Latest timestamp across both sides"""

    side0_as_of: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp of the side 0 OI sample"""

    side1_as_of: OptionalNullable[RFC3339DateTime] = UNSET
    """Timestamp of the side 1 OI sample"""


class Hip4AggregatedOiDict(TypedDict):
    side0_open_interest_contracts: NotRequired[float | None]
    side1_open_interest_contracts: NotRequired[float | None]
    outcome_display_open_interest_contracts: NotRequired[float | None]
    paired_set_supply_contracts: NotRequired[float | None]
    side_supply_parity: NotRequired[bool | None]
    currency: Literal["USDH"]
    as_of: NotRequired[RFC3339DateTime | None]
    side0_as_of: NotRequired[RFC3339DateTime | None]
    side1_as_of: NotRequired[RFC3339DateTime | None]
