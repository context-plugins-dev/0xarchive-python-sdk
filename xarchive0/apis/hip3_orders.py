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
from ..errors.get_hip3_trigger_levels_error import GetHip3TriggerLevelsErrorBody, get_hip3_trigger_levels_error_mapper
from ..errors.get_hip3_trigger_levels_history_error import (
    GetHip3TriggerLevelsHistoryErrorBody,
    get_hip3_trigger_levels_history_error_mapper,
)
from ..models.api_response_trigger_levels import ApiResponseTriggerLevels
from ..models.api_response_trigger_levels_history import ApiResponseTriggerLevelsHistory
from ..models.enums.side0_xarchive_hip3_liquidations_api import Side0XarchiveHip3LiquidationsApiOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class Hip3Orders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3OrdersWithRawResponse(client, server, auth)

    def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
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
            Get HIP-3 trigger levels

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_trigger_levels(
                symbol,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_trigger_levels_history(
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
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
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
            Get HIP-3 trigger levels history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_trigger_levels_history(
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

    @property
    def with_raw_response(self) -> Hip3OrdersWithRawResponse:
        return self._with_raw_response


class AsyncHip3Orders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3OrdersWithRawResponse(client, server, auth)

    async def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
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
            Get HIP-3 trigger levels

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_trigger_levels(
                symbol,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_trigger_levels_history(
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
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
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
            Get HIP-3 trigger levels history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_trigger_levels_history(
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

    @property
    def with_raw_response(self) -> AsyncHip3OrdersWithRawResponse:
        return self._with_raw_response


class Hip3OrdersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHip3TriggerLevelsErrorBody]:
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XarchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hip3_trigger_levels_error_mapper,
            request_options=request_options,
        )

    def get_hip3_trigger_levels_history(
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
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHip3TriggerLevelsHistoryErrorBody]:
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XarchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hip3_trigger_levels_history_error_mapper,
            request_options=request_options,
        )


class AsyncHip3OrdersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHip3TriggerLevelsErrorBody]:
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XarchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hip3_trigger_levels_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_trigger_levels_history(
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
        side: Side0XarchiveHip3LiquidationsApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHip3TriggerLevelsHistoryErrorBody]:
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XarchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hip3_trigger_levels_history_error_mapper,
            request_options=request_options,
        )
