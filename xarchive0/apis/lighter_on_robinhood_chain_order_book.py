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
from ..errors.get_rh_lighter_orderbook_error import (
    GetRhLighterOrderbookErrorBody,
    get_rh_lighter_orderbook_error_mapper,
)
from ..errors.get_rh_lighter_orderbook_history_error import (
    GetRhLighterOrderbookHistoryErrorBody,
    get_rh_lighter_orderbook_history_error_mapper,
)
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..models.enums.granularity0_xarchive_lighter_on_robinhood_chain_order_book_api import (
    Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi,
    Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr,
)
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class LighterOnRobinhoodChainOrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterOnRobinhoodChainOrderBookWithRawResponse(client, server, auth)

    def get_rh_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        depth: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest Lighter on Robinhood Chain L2 order book, or the book at a specific timestamp. Returns price,
        size, and order count at each level. Served from August 22, 2026 18:43 UTC. The book's ``timestamp`` is the time
        of its last recorded change at or before the requested instant, or of the checkpoint when nothing changed after
        it (for the latest book, the newest of these), not the instant requested.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            timestamp: Instant to read. If not provided, returns latest snapshot. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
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
            Order book snapshot

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_rh_lighter_orderbook(
                symbol,
                timestamp=timestamp,
                depth=depth,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_rh_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        cursor_seq: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None
        ) = Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi.CHECKPOINT,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical Lighter on Robinhood Chain L2 order book snapshots within a time range with configurable
        resolution. History starts August 22, 2026 18:43 UTC at every granularity. Use the ``granularity`` parameter to
        control data resolution. At ``30s``, ``10s`` and ``1s`` granularity, a window that ends after the book's newest
        recorded change or checkpoint stops there instead of repeating the last book up to ``end``.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            cursor_seq: ``granularity=tick`` only: the ``data.next_cursor_seq`` of the previous page, sent with
                ``cursor``. Many deltas share a millisecond, so tick paging needs both. Ignored at other granularities.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. History starts August 22, 2026
                18:43 UTC at every granularity. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit
                per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format
                changes to return ``checkpoint`` and ``deltas`` instead of a ``data`` array. ``60s`` and ``1m`` are
                accepted for ``checkpoint``, and ``delta`` and ``deltas`` for ``tick``. An unrecognised value is
                currently served as ``checkpoint``.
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
            List of order book snapshots

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_rh_lighter_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                cursor_seq=cursor_seq,
                limit=limit,
                depth=depth,
                granularity=granularity,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LighterOnRobinhoodChainOrderBookWithRawResponse:
        return self._with_raw_response


class AsyncLighterOnRobinhoodChainOrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterOnRobinhoodChainOrderBookWithRawResponse(client, server, auth)

    async def get_rh_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        depth: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest Lighter on Robinhood Chain L2 order book, or the book at a specific timestamp. Returns price,
        size, and order count at each level. Served from August 22, 2026 18:43 UTC. The book's ``timestamp`` is the time
        of its last recorded change at or before the requested instant, or of the checkpoint when nothing changed after
        it (for the latest book, the newest of these), not the instant requested.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            timestamp: Instant to read. If not provided, returns latest snapshot. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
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
            Order book snapshot

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rh_lighter_orderbook(
                symbol,
                timestamp=timestamp,
                depth=depth,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_rh_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        cursor_seq: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None
        ) = Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi.CHECKPOINT,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical Lighter on Robinhood Chain L2 order book snapshots within a time range with configurable
        resolution. History starts August 22, 2026 18:43 UTC at every granularity. Use the ``granularity`` parameter to
        control data resolution. At ``30s``, ``10s`` and ``1s`` granularity, a window that ends after the book's newest
        recorded change or checkpoint stops there instead of repeating the last book up to ``end``.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            cursor_seq: ``granularity=tick`` only: the ``data.next_cursor_seq`` of the previous page, sent with
                ``cursor``. Many deltas share a millisecond, so tick paging needs both. Ignored at other granularities.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. History starts August 22, 2026
                18:43 UTC at every granularity. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit
                per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format
                changes to return ``checkpoint`` and ``deltas`` instead of a ``data`` array. ``60s`` and ``1m`` are
                accepted for ``checkpoint``, and ``delta`` and ``deltas`` for ``tick``. An unrecognised value is
                currently served as ``checkpoint``.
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
            List of order book snapshots

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rh_lighter_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                cursor_seq=cursor_seq,
                limit=limit,
                depth=depth,
                granularity=granularity,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterOnRobinhoodChainOrderBookWithRawResponse:
        return self._with_raw_response


class LighterOnRobinhoodChainOrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_rh_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        depth: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetRhLighterOrderbookErrorBody]:
        """Get the latest Lighter on Robinhood Chain L2 order book, or the book at a specific timestamp. Returns price,
        size, and order count at each level. Served from August 22, 2026 18:43 UTC. The book's ``timestamp`` is the time
        of its last recorded change at or before the requested instant, or of the checkpoint when nothing changed after
        it (for the latest book, the newest of these), not the instant requested.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            timestamp: Instant to read. If not provided, returns latest snapshot. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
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
            url_template=self._server.default("/v1/rh-lighter/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("timestamp", timestamp),
                param[int | None]("depth", depth),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_rh_lighter_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_rh_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        cursor_seq: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None
        ) = Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi.CHECKPOINT,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetRhLighterOrderbookHistoryErrorBody]:
        """Get historical Lighter on Robinhood Chain L2 order book snapshots within a time range with configurable
        resolution. History starts August 22, 2026 18:43 UTC at every granularity. Use the ``granularity`` parameter to
        control data resolution. At ``30s``, ``10s`` and ``1s`` granularity, a window that ends after the book's newest
        recorded change or checkpoint stops there instead of repeating the last book up to ``end``.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            cursor_seq: ``granularity=tick`` only: the ``data.next_cursor_seq`` of the previous page, sent with
                ``cursor``. Many deltas share a millisecond, so tick paging needs both. Ignored at other granularities.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. History starts August 22, 2026
                18:43 UTC at every granularity. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit
                per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format
                changes to return ``checkpoint`` and ``deltas`` instead of a ``data`` array. ``60s`` and ``1m`` are
                accepted for ``checkpoint``, and ``delta`` and ``deltas`` for ``tick``. An unrecognised value is
                currently served as ``checkpoint``.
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
            url_template=self._server.default("/v1/rh-lighter/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("cursor_seq", cursor_seq),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
                param[Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None]("granularity", granularity),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_rh_lighter_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncLighterOnRobinhoodChainOrderBookWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def get_rh_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        depth: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetRhLighterOrderbookErrorBody]:
        """Get the latest Lighter on Robinhood Chain L2 order book, or the book at a specific timestamp. Returns price,
        size, and order count at each level. Served from August 22, 2026 18:43 UTC. The book's ``timestamp`` is the time
        of its last recorded change at or before the requested instant, or of the checkpoint when nothing changed after
        it (for the latest book, the newest of these), not the instant requested.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            timestamp: Instant to read. If not provided, returns latest snapshot. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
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
            url_template=self._server.default("/v1/rh-lighter/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("timestamp", timestamp),
                param[int | None]("depth", depth),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_rh_lighter_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_rh_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        cursor_seq: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None
        ) = Granularity0XarchiveLighterOnRobinhoodChainOrderBookApi.CHECKPOINT,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetRhLighterOrderbookHistoryErrorBody]:
        """Get historical Lighter on Robinhood Chain L2 order book snapshots within a time range with configurable
        resolution. History starts August 22, 2026 18:43 UTC at every granularity. Use the ``granularity`` parameter to
        control data resolution. At ``30s``, ``10s`` and ``1s`` granularity, a window that ends after the book's newest
        recorded change or checkpoint stops there instead of repeating the last book up to ``end``.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            cursor_seq: ``granularity=tick`` only: the ``data.next_cursor_seq`` of the previous page, sent with
                ``cursor``. Many deltas share a millisecond, so tick paging needs both. Ignored at other granularities.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. History starts August 22, 2026
                18:43 UTC at every granularity. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit
                per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format
                changes to return ``checkpoint`` and ``deltas`` instead of a ``data`` array. ``60s`` and ``1m`` are
                accepted for ``checkpoint``, and ``delta`` and ``deltas`` for ``tick``. An unrecognised value is
                currently served as ``checkpoint``.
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
            url_template=self._server.default("/v1/rh-lighter/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("cursor_seq", cursor_seq),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
                param[Granularity0XarchiveLighterOnRobinhoodChainOrderBookApiOrStr | None]("granularity", granularity),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_rh_lighter_orderbook_history_error_mapper,
            request_options=request_options,
        )
