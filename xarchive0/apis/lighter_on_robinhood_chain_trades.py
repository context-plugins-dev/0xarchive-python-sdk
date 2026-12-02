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
from ..errors.get_rh_lighter_recent_trades_error import (
    GetRhLighterRecentTradesErrorBody,
    get_rh_lighter_recent_trades_error_mapper,
)
from ..errors.get_rh_lighter_trades_error import GetRhLighterTradesErrorBody, get_rh_lighter_trades_error_mapper
from ..models.api_response_lighter_trade_array import ApiResponseLighterTradeArray
from ..models.enums.side10_x_archive_lighter_on_robinhood_chain_trades_api import (
    Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr,
)
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class LighterOnRobinhoodChainTrades:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterOnRobinhoodChainTradesWithRawResponse(client, server, auth)

    def get_rh_lighter_recent_trades(
        self,
        symbol: str,
        *,
        limit: int | None = 100,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray:
        """Get the most recent Lighter on Robinhood Chain trades, ordered by timestamp descending. Includes preliminary
        real-time rows (``source: "ws"``) past ``meta.finalized_through``; ``meta.preliminary_row_count`` reports how
        many rows in the page are not final yet.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            limit: Maximum number of trades (default: 100, max: 50000).
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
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
            List of recent trades

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_rh_lighter_recent_trades(
                symbol, limit=limit, side=side, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_rh_lighter_trades(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray:
        """Get canonical Lighter on Robinhood Chain trades (two fill rows per trade, one per account) within a time
        range. Served from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical only: ``end`` is clamped
        to ``meta.finalized_through``, about a day behind real time, and ``meta.requested_end`` plus ``meta.clamped_to``
        report a clamp. Use ``/recent`` for the preliminary tier.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of trades (default: 100, max: 50000).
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
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_rh_lighter_trades(
                symbol,
                start=start,
                end=end,
                side=side,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LighterOnRobinhoodChainTradesWithRawResponse:
        return self._with_raw_response


class AsyncLighterOnRobinhoodChainTrades:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterOnRobinhoodChainTradesWithRawResponse(client, server, auth)

    async def get_rh_lighter_recent_trades(
        self,
        symbol: str,
        *,
        limit: int | None = 100,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray:
        """Get the most recent Lighter on Robinhood Chain trades, ordered by timestamp descending. Includes preliminary
        real-time rows (``source: "ws"``) past ``meta.finalized_through``; ``meta.preliminary_row_count`` reports how
        many rows in the page are not final yet.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            limit: Maximum number of trades (default: 100, max: 50000).
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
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
            List of recent trades

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rh_lighter_recent_trades(
                symbol, limit=limit, side=side, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_rh_lighter_trades(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray:
        """Get canonical Lighter on Robinhood Chain trades (two fill rows per trade, one per account) within a time
        range. Served from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical only: ``end`` is clamped
        to ``meta.finalized_through``, about a day behind real time, and ``meta.requested_end`` plus ``meta.clamped_to``
        report a clamp. Use ``/recent`` for the preliminary tier.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of trades (default: 100, max: 50000).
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
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rh_lighter_trades(
                symbol,
                start=start,
                end=end,
                side=side,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterOnRobinhoodChainTradesWithRawResponse:
        return self._with_raw_response


class LighterOnRobinhoodChainTradesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_rh_lighter_recent_trades(
        self,
        symbol: str,
        *,
        limit: int | None = 100,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray, GetRhLighterRecentTradesErrorBody]:
        """Get the most recent Lighter on Robinhood Chain trades, ordered by timestamp descending. Includes preliminary
        real-time rows (``source: "ws"``) past ``meta.finalized_through``; ``meta.preliminary_row_count`` reports how
        many rows in the page are not final yet.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            limit: Maximum number of trades (default: 100, max: 50000).
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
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
            url_template=self._server.default("/v1/rh-lighter/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("limit", limit),
                param[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterTradeArray],
            error_mapper=get_rh_lighter_recent_trades_error_mapper,
            request_options=request_options,
        )

    def get_rh_lighter_trades(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray, GetRhLighterTradesErrorBody]:
        """Get canonical Lighter on Robinhood Chain trades (two fill rows per trade, one per account) within a time
        range. Served from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical only: ``end`` is clamped
        to ``meta.finalized_through``, about a day behind real time, and ``meta.requested_end`` plus ``meta.clamped_to``
        report a clamp. Use ``/recent`` for the preliminary tier.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of trades (default: 100, max: 50000).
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
            url_template=self._server.default("/v1/rh-lighter/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None]("side", side),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterTradeArray],
            error_mapper=get_rh_lighter_trades_error_mapper,
            request_options=request_options,
        )


class AsyncLighterOnRobinhoodChainTradesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_rh_lighter_recent_trades(
        self,
        symbol: str,
        *,
        limit: int | None = 100,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray, GetRhLighterRecentTradesErrorBody]:
        """Get the most recent Lighter on Robinhood Chain trades, ordered by timestamp descending. Includes preliminary
        real-time rows (``source: "ws"``) past ``meta.finalized_through``; ``meta.preliminary_row_count`` reports how
        many rows in the page are not final yet.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            limit: Maximum number of trades (default: 100, max: 50000).
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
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
            url_template=self._server.default("/v1/rh-lighter/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("limit", limit),
                param[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None]("side", side),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterTradeArray],
            error_mapper=get_rh_lighter_recent_trades_error_mapper,
            request_options=request_options,
        )

    async def get_rh_lighter_trades(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray, GetRhLighterTradesErrorBody]:
        """Get canonical Lighter on Robinhood Chain trades (two fill rows per trade, one per account) within a time
        range. Served from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical only: ``end`` is clamped
        to ``meta.finalized_through``, about a day behind real time, and ``meta.requested_end`` plus ``meta.clamped_to``
        report a clamp. Use ``/recent`` for the preliminary tier.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            side: Keep one side of the tape: ``buy`` or ``sell`` (case-insensitive). Omit it for both. The filter runs
                before paging, so a full page still holds ``limit`` matching trades and the cursor pages the filtered
                tape. Any other value answers 400 ``invalid_parameter`` with ``param`` and ``valid_values``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of trades (default: 100, max: 50000).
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
            url_template=self._server.default("/v1/rh-lighter/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None]("side", side),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterTradeArray],
            error_mapper=get_rh_lighter_trades_error_mapper,
            request_options=request_options,
        )
