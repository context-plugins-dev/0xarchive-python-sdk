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
from ..errors.get_rh_lighter_candles_error import GetRhLighterCandlesErrorBody, get_rh_lighter_candles_error_mapper
from ..models.api_response_candle_array0_x_archive_lighter_on_robinhood_chain_candles_api import (
    ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi,
)
from ..models.enums.interval0_x_archive_hip3_builder_perps_candles_api import (
    Interval0XArchiveHip3BuilderPerpsCandlesApi,
    Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr,
)
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class LighterOnRobinhoodChainCandles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterOnRobinhoodChainCandlesWithRawResponse(client, server, auth)

    def get_rh_lighter_candles(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi:
        """Get Lighter on Robinhood Chain OHLCV candles derived from canonical trades, from June 26, 2026. Supports
        intervals from 1 minute to 1 week. Until candles are enabled for this deployment the route answers with an error
        instead of empty data.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            interval: Candle interval (default: 1h)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of candles (default: 100, max: 10000).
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
            List of OHLCV candles with cursor for next page

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_rh_lighter_candles(
                symbol,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LighterOnRobinhoodChainCandlesWithRawResponse:
        return self._with_raw_response


class AsyncLighterOnRobinhoodChainCandles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterOnRobinhoodChainCandlesWithRawResponse(client, server, auth)

    async def get_rh_lighter_candles(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi:
        """Get Lighter on Robinhood Chain OHLCV candles derived from canonical trades, from June 26, 2026. Supports
        intervals from 1 minute to 1 week. Until candles are enabled for this deployment the route answers with an error
        instead of empty data.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            interval: Candle interval (default: 1h)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of candles (default: 100, max: 10000).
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
            List of OHLCV candles with cursor for next page

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rh_lighter_candles(
                symbol,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterOnRobinhoodChainCandlesWithRawResponse:
        return self._with_raw_response


class LighterOnRobinhoodChainCandlesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_rh_lighter_candles(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi, GetRhLighterCandlesErrorBody]:
        """Get Lighter on Robinhood Chain OHLCV candles derived from canonical trades, from June 26, 2026. Supports
        intervals from 1 minute to 1 week. Until candles are enabled for this deployment the route answers with an error
        instead of empty data.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            interval: Candle interval (default: 1h)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of candles (default: 100, max: 10000).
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
            url_template=self._server.default("/v1/rh-lighter/candles/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi],
            error_mapper=get_rh_lighter_candles_error_mapper,
            request_options=request_options,
        )


class AsyncLighterOnRobinhoodChainCandlesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_rh_lighter_candles(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi, GetRhLighterCandlesErrorBody]:
        """Get Lighter on Robinhood Chain OHLCV candles derived from canonical trades, from June 26, 2026. Supports
        intervals from 1 minute to 1 week. Until candles are enabled for this deployment the route answers with an error
        instead of empty data.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot
                pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments.
            start: Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            interval: Candle interval (default: 1h)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of candles (default: 100, max: 10000).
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
            url_template=self._server.default("/v1/rh-lighter/candles/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi],
            error_mapper=get_rh_lighter_candles_error_mapper,
            request_options=request_options,
        )
