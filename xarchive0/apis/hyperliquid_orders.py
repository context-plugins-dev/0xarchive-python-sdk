from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_hyperliquid_order_flow_error import (
    GetHyperliquidOrderFlowErrorBody,
    get_hyperliquid_order_flow_error_mapper,
)
from ..errors.get_hyperliquid_order_history_error import (
    GetHyperliquidOrderHistoryErrorBody,
    get_hyperliquid_order_history_error_mapper,
)
from ..errors.get_hyperliquid_tpsl_error import GetHyperliquidTpslErrorBody, get_hyperliquid_tpsl_error_mapper
from ..errors.get_hyperliquid_trigger_levels_error import (
    GetHyperliquidTriggerLevelsErrorBody,
    get_hyperliquid_trigger_levels_error_mapper,
)
from ..errors.get_hyperliquid_trigger_levels_history_error import (
    GetHyperliquidTriggerLevelsHistoryErrorBody,
    get_hyperliquid_trigger_levels_history_error_mapper,
)
from ..errors.get_hyperliquid_twap_error import GetHyperliquidTwapErrorBody, get_hyperliquid_twap_error_mapper
from ..errors.get_hyperliquid_user_twap_error import (
    GetHyperliquidUserTwapErrorBody,
    get_hyperliquid_user_twap_error_mapper,
)
from ..models.api_response_trigger_levels import ApiResponseTriggerLevels
from ..models.api_response_trigger_levels_history import ApiResponseTriggerLevelsHistory
from ..models.api_response_twap_array import ApiResponseTwapArray
from ..models.enums.granularity import Granularity, GranularityOrStr
from ..models.enums.interval0_xarchive_hip3_builder_perps_orders_api import (
    Interval0XarchiveHip3BuilderPerpsOrdersApi,
    Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr,
)
from ..models.enums.side_bid import SideBidOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..models.v1_hyperliquid_orders_flow_response import V1HyperliquidOrdersFlowResponse
from ..models.v1_hyperliquid_orders_history_response import V1HyperliquidOrdersHistoryResponse
from ..models.v1_hyperliquid_orders_tpsl_response import V1HyperliquidOrdersTpslResponse
from ..server.server import Server


class HyperliquidOrders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidOrdersWithRawResponse(client, server, auth)

    def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: (
            Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None
        ) = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M,
        granularity: GranularityOrStr | None = Granularity._1M,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersFlowResponse:
        """Get order flow aggregation for a symbol, in buckets of ``interval`` (1m by default). Shows order placement
        and cancellation rates over time.

        **Buckets:** each bucket is labelled by its open time in UTC, and buckets open on multiples of the bucket width
        since the Unix epoch. A bucket with no order events is omitted. A bucket counts only the events inside ``[start,
        end)``, so when ``start`` or ``end`` falls inside a bucket, that first or last bucket is partial; ``start`` and
        ``end`` on bucket opens give whole buckets.

        **Pagination:** results are oldest first. When ``meta.has_more`` is ``true``, pass the string
        ``meta.next_cursor`` unchanged as ``cursor`` with the same filters to get the next page. Stop when
        ``meta.has_more`` is ``false``.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, inclusive (default: 24 hours before now). Accepts Unix milliseconds or an RFC 3339
                UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp, exclusive (default: now). Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Pagination cursor: use the string ``meta.next_cursor`` returned when ``meta.has_more`` is ``true``,
                passed back unchanged with the same filters. Do not parse or construct it. Stop when ``meta.has_more``
                is ``false``.
            limit: Maximum number of buckets, oldest first (default: 1000, max: 10000)
            interval: Bucket width: ``1m`` (default), ``5m``, ``15m`` or ``1h``. Case-sensitive. Any other value answers
                400.
            granularity: Deprecated alias of ``interval``. ``interval`` wins when both are sent.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order flow aggregation data

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                granularity=granularity,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: str | None = None,
        order_type: str | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersHistoryResponse:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Keep events whose status equals this value exactly (case-sensitive), as Hyperliquid names it: for
                example ``open``, ``filled``, ``canceled``, ``triggered``, ``rejected``, ``marginCanceled``,
                ``reduceOnlyCanceled``, ``selfTradeCanceled`` or ``siblingFilledCanceled``.
            order_type: Keep events whose order type equals this value exactly (case-sensitive), as Hyperliquid names
                it: for example ``Limit``, ``Stop Market``, ``Stop Limit``, ``Take Profit Market`` or ``Take Profit
                Limit``.
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            user: Keep events for this wallet address. Exact match: send the address as it appears in responses
                (lowercase ``0x`` hex).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_order_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                status=status,
                order_type=order_type,
                triggered=triggered,
                user=user,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        triggered: bool | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersTpslResponse:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TP/SL order events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_tpsl(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                user=user,
                triggered=triggered,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map: ``as_of`` is the block time of the newest
        trigger-order event it reflects and ``as_of_block`` the last block it reflects, both ``null`` when unknown.
        Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_trigger_levels(
                symbol,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, inclusive. Default: 24 hours before end. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Range end, inclusive. Default: now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_trigger_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_twap(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTwapArray:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one Hyperliquid perpetual market. History starts June 17, 2026 18:00 UTC; a
        window that ends before then returns an empty page with ``meta.coverage_from`` and ``meta.notice``. Events are
        ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never ends partway
        through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            symbol: Hyperliquid perpetual symbol, case-insensitive (e.g., BTC, HYPE)
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TWAP order status events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_twap(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_user_twap(
        self,
        user: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTwapArray:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one wallet on Hyperliquid perpetuals. History starts June 17, 2026 18:00 UTC.
        Events are ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never
        ends partway through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            user: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TWAP order status events for the wallet

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_user_twap(
                user,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidOrdersWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidOrders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidOrdersWithRawResponse(client, server, auth)

    async def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: (
            Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None
        ) = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M,
        granularity: GranularityOrStr | None = Granularity._1M,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersFlowResponse:
        """Get order flow aggregation for a symbol, in buckets of ``interval`` (1m by default). Shows order placement
        and cancellation rates over time.

        **Buckets:** each bucket is labelled by its open time in UTC, and buckets open on multiples of the bucket width
        since the Unix epoch. A bucket with no order events is omitted. A bucket counts only the events inside ``[start,
        end)``, so when ``start`` or ``end`` falls inside a bucket, that first or last bucket is partial; ``start`` and
        ``end`` on bucket opens give whole buckets.

        **Pagination:** results are oldest first. When ``meta.has_more`` is ``true``, pass the string
        ``meta.next_cursor`` unchanged as ``cursor`` with the same filters to get the next page. Stop when
        ``meta.has_more`` is ``false``.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, inclusive (default: 24 hours before now). Accepts Unix milliseconds or an RFC 3339
                UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp, exclusive (default: now). Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Pagination cursor: use the string ``meta.next_cursor`` returned when ``meta.has_more`` is ``true``,
                passed back unchanged with the same filters. Do not parse or construct it. Stop when ``meta.has_more``
                is ``false``.
            limit: Maximum number of buckets, oldest first (default: 1000, max: 10000)
            interval: Bucket width: ``1m`` (default), ``5m``, ``15m`` or ``1h``. Case-sensitive. Any other value answers
                400.
            granularity: Deprecated alias of ``interval``. ``interval`` wins when both are sent.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order flow aggregation data

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                granularity=granularity,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: str | None = None,
        order_type: str | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersHistoryResponse:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Keep events whose status equals this value exactly (case-sensitive), as Hyperliquid names it: for
                example ``open``, ``filled``, ``canceled``, ``triggered``, ``rejected``, ``marginCanceled``,
                ``reduceOnlyCanceled``, ``selfTradeCanceled`` or ``siblingFilledCanceled``.
            order_type: Keep events whose order type equals this value exactly (case-sensitive), as Hyperliquid names
                it: for example ``Limit``, ``Stop Market``, ``Stop Limit``, ``Take Profit Market`` or ``Take Profit
                Limit``.
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            user: Keep events for this wallet address. Exact match: send the address as it appears in responses
                (lowercase ``0x`` hex).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_order_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                status=status,
                order_type=order_type,
                triggered=triggered,
                user=user,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        triggered: bool | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersTpslResponse:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TP/SL order events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_tpsl(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                user=user,
                triggered=triggered,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map: ``as_of`` is the block time of the newest
        trigger-order event it reflects and ``as_of_block`` the last block it reflects, both ``null`` when unknown.
        Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_trigger_levels(
                symbol,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, inclusive. Default: 24 hours before end. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Range end, inclusive. Default: now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_trigger_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_twap(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTwapArray:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one Hyperliquid perpetual market. History starts June 17, 2026 18:00 UTC; a
        window that ends before then returns an empty page with ``meta.coverage_from`` and ``meta.notice``. Events are
        ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never ends partway
        through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            symbol: Hyperliquid perpetual symbol, case-insensitive (e.g., BTC, HYPE)
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TWAP order status events

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_twap(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_user_twap(
        self,
        user: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTwapArray:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one wallet on Hyperliquid perpetuals. History starts June 17, 2026 18:00 UTC.
        Events are ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never
        ends partway through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            user: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TWAP order status events for the wallet

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_user_twap(
                user,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidOrdersWithRawResponse:
        return self._with_raw_response


class HyperliquidOrdersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: (
            Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None
        ) = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M,
        granularity: GranularityOrStr | None = Granularity._1M,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]:
        """Get order flow aggregation for a symbol, in buckets of ``interval`` (1m by default). Shows order placement
        and cancellation rates over time.

        **Buckets:** each bucket is labelled by its open time in UTC, and buckets open on multiples of the bucket width
        since the Unix epoch. A bucket with no order events is omitted. A bucket counts only the events inside ``[start,
        end)``, so when ``start`` or ``end`` falls inside a bucket, that first or last bucket is partial; ``start`` and
        ``end`` on bucket opens give whole buckets.

        **Pagination:** results are oldest first. When ``meta.has_more`` is ``true``, pass the string
        ``meta.next_cursor`` unchanged as ``cursor`` with the same filters to get the next page. Stop when
        ``meta.has_more`` is ``false``.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, inclusive (default: 24 hours before now). Accepts Unix milliseconds or an RFC 3339
                UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp, exclusive (default: now). Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Pagination cursor: use the string ``meta.next_cursor`` returned when ``meta.has_more`` is ``true``,
                passed back unchanged with the same filters. Do not parse or construct it. Stop when ``meta.has_more``
                is ``false``.
            limit: Maximum number of buckets, oldest first (default: 1000, max: 10000)
            interval: Bucket width: ``1m`` (default), ``5m``, ``15m`` or ``1h``. Case-sensitive. Any other value answers
                400.
            granularity: Deprecated alias of ``interval``. ``interval`` wins when both are sent.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None]("interval", interval),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersFlowResponse],
            error_mapper=get_hyperliquid_order_flow_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: str | None = None,
        order_type: str | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Keep events whose status equals this value exactly (case-sensitive), as Hyperliquid names it: for
                example ``open``, ``filled``, ``canceled``, ``triggered``, ``rejected``, ``marginCanceled``,
                ``reduceOnlyCanceled``, ``selfTradeCanceled`` or ``siblingFilledCanceled``.
            order_type: Keep events whose order type equals this value exactly (case-sensitive), as Hyperliquid names
                it: for example ``Limit``, ``Stop Market``, ``Stop Limit``, ``Take Profit Market`` or ``Take Profit
                Limit``.
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            user: Keep events for this wallet address. Exact match: send the address as it appears in responses
                (lowercase ``0x`` hex).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("status", status),
                param[str | None]("order_type", order_type),
                param[bool | None]("triggered", triggered),
                param[str | None]("user", user),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersHistoryResponse],
            error_mapper=get_hyperliquid_order_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        triggered: bool | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
                param[bool | None]("triggered", triggered),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersTpslResponse],
            error_mapper=get_hyperliquid_tpsl_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map: ``as_of`` is the block time of the newest
        trigger-order event it reflects and ``as_of_block`` the last block it reflects, both ``null`` when unknown.
        Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[SideBidOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hyperliquid_trigger_levels_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, inclusive. Default: 24 hours before end. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Range end, inclusive. Default: now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[SideBidOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hyperliquid_trigger_levels_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_twap(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTwapArray, GetHyperliquidTwapErrorBody]:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one Hyperliquid perpetual market. History starts June 17, 2026 18:00 UTC; a
        window that ends before then returns an empty page with ``meta.coverage_from`` and ``meta.notice``. Events are
        ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never ends partway
        through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            symbol: Hyperliquid perpetual symbol, case-insensitive (e.g., BTC, HYPE)
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/twap/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTwapArray],
            error_mapper=get_hyperliquid_twap_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_user_twap(
        self,
        user: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTwapArray, GetHyperliquidUserTwapErrorBody]:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one wallet on Hyperliquid perpetuals. History starts June 17, 2026 18:00 UTC.
        Events are ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never
        ends partway through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            user: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/twap/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTwapArray],
            error_mapper=get_hyperliquid_user_twap_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidOrdersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: (
            Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None
        ) = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M,
        granularity: GranularityOrStr | None = Granularity._1M,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]:
        """Get order flow aggregation for a symbol, in buckets of ``interval`` (1m by default). Shows order placement
        and cancellation rates over time.

        **Buckets:** each bucket is labelled by its open time in UTC, and buckets open on multiples of the bucket width
        since the Unix epoch. A bucket with no order events is omitted. A bucket counts only the events inside ``[start,
        end)``, so when ``start`` or ``end`` falls inside a bucket, that first or last bucket is partial; ``start`` and
        ``end`` on bucket opens give whole buckets.

        **Pagination:** results are oldest first. When ``meta.has_more`` is ``true``, pass the string
        ``meta.next_cursor`` unchanged as ``cursor`` with the same filters to get the next page. Stop when
        ``meta.has_more`` is ``false``.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, inclusive (default: 24 hours before now). Accepts Unix milliseconds or an RFC 3339
                UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp, exclusive (default: now). Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Pagination cursor: use the string ``meta.next_cursor`` returned when ``meta.has_more`` is ``true``,
                passed back unchanged with the same filters. Do not parse or construct it. Stop when ``meta.has_more``
                is ``false``.
            limit: Maximum number of buckets, oldest first (default: 1000, max: 10000)
            interval: Bucket width: ``1m`` (default), ``5m``, ``15m`` or ``1h``. Case-sensitive. Any other value answers
                400.
            granularity: Deprecated alias of ``interval``. ``interval`` wins when both are sent.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None]("interval", interval),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersFlowResponse],
            error_mapper=get_hyperliquid_order_flow_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: str | None = None,
        order_type: str | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Keep events whose status equals this value exactly (case-sensitive), as Hyperliquid names it: for
                example ``open``, ``filled``, ``canceled``, ``triggered``, ``rejected``, ``marginCanceled``,
                ``reduceOnlyCanceled``, ``selfTradeCanceled`` or ``siblingFilledCanceled``.
            order_type: Keep events whose order type equals this value exactly (case-sensitive), as Hyperliquid names
                it: for example ``Limit``, ``Stop Market``, ``Stop Limit``, ``Take Profit Market`` or ``Take Profit
                Limit``.
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            user: Keep events for this wallet address. Exact match: send the address as it appears in responses
                (lowercase ``0x`` hex).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("status", status),
                param[str | None]("order_type", order_type),
                param[bool | None]("triggered", triggered),
                param[str | None]("user", user),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersHistoryResponse],
            error_mapper=get_hyperliquid_order_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        triggered: bool | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            triggered: ``true`` keeps only events with status ``triggered``; ``false`` keeps every other event. Omit it
                for all events.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
                param[bool | None]("triggered", triggered),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersTpslResponse],
            error_mapper=get_hyperliquid_tpsl_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map: ``as_of`` is the block time of the newest
        trigger-order event it reflects and ``as_of_block`` the last block it reflects, both ``null`` when unknown.
        Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[SideBidOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hyperliquid_trigger_levels_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: SideBidOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, inclusive. Default: 24 hours before end. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Range end, inclusive. Default: now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[SideBidOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hyperliquid_trigger_levels_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_twap(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTwapArray, GetHyperliquidTwapErrorBody]:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one Hyperliquid perpetual market. History starts June 17, 2026 18:00 UTC; a
        window that ends before then returns an empty page with ``meta.coverage_from`` and ``meta.notice``. Events are
        ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never ends partway
        through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            symbol: Hyperliquid perpetual symbol, case-insensitive (e.g., BTC, HYPE)
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/twap/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTwapArray],
            error_mapper=get_hyperliquid_twap_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_user_twap(
        self,
        user: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTwapArray, GetHyperliquidUserTwapErrorBody]:
        """TWAP order status events: ``activated``, ``waitingForTrigger``, ``finished``, ``terminated``, ``stopped``,
        and ``error``. Each event carries the TWAP size, executed size and notional, duration, and trigger settings.
        This route returns the events of one wallet on Hyperliquid perpetuals. History starts June 17, 2026 18:00 UTC.
        Events are ordered oldest first. Page with ``meta.next_cursor`` until ``meta.has_more`` is false. A page never
        ends partway through a millisecond, so it can hold fewer events than ``limit``.

        Args:
            user: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Start of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to 24 hours ago.
            end: End of the window: Unix milliseconds or an RFC 3339 timestamp. Defaults to now.
            cursor: Value of ``meta.next_cursor`` from the previous page. The next page starts after it.
            limit: Maximum number of events to return (default: 100, max: 1000; larger values are capped at 1000).
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/twap/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTwapArray],
            error_mapper=get_hyperliquid_user_twap_error_mapper,
            request_options=request_options,
        )
